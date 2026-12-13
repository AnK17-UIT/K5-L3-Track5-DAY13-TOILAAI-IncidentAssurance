#!/usr/bin/env python3
"""Kiểm phần hạ tầng tùy chọn (H1, H2) và ghi bằng chứng vào ha-tang/bang-chung/. Nhóm không sửa file này.

    python3 ha-tang/kiem_ha_tang.py --trace     # H1: đọc trace từ Jaeger, kiểm còn mã khách thô hay băm trần không
    python3 ha-tang/kiem_ha_tang.py --pii       # H2: đo Presidio trên tập nhãn cong-nghe/nhan-pii.jsonl

Thoát 0 khi phần được kiểm đạt, 1 khi chưa đạt, 2 khi chưa chạy được (chưa bật Docker, chưa có dữ liệu).
Bộ kiểm chỉ in số tổng và tên thuộc tính, không in giá trị nào lấy từ trace. Chỉ gọi tới 127.0.0.1."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC.parent
BANG_CHUNG = THU_MUC / "bang-chung"
TRACE_FILE = GOC / "ket-qua" / "trace-otlp.json"
CAU_HINH_COLLECTOR = THU_MUC / "otel-collector.yaml"
DICH_VU = "tro-ly-caseco"
MA_KH = re.compile(r"(?i)\bKH[-_ ]?\d{4}\b")
HEX = re.compile(r"[0-9a-f]{8,}", re.I)


def _sha256(p: Path) -> str | None:
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None


def _ghi(ten: str, du_lieu: dict) -> Path:
    BANG_CHUNG.mkdir(exist_ok=True)
    p = BANG_CHUNG / ten
    p.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return p


# ---------------------------------------------------------------- H1: trace

def _bam_tran() -> dict[int, set[str]]:
    """Mọi cách băm trần (không muối) của 10.000 mã khách, theo độ dài chuỗi hex. Dùng để phát hiện bút danh dò ngược được."""
    tat_ca = set()
    for i in range(10000):
        for dang in (f"KH-{i:04d}", f"kh-{i:04d}", f"KH{i:04d}", f"{i:04d}"):
            b = dang.encode()
            tat_ca.update((hashlib.md5(b).hexdigest(), hashlib.sha1(b).hexdigest(), hashlib.sha256(b).hexdigest()))
    return {0: tat_ca}


def _la_bam_tran(token: str, bang: dict[int, set[str]]) -> bool:
    n = len(token)
    if n not in bang:  # bút danh cắt ngắn từ băm trần vẫn dò ngược được
        bang[n] = {h[:n] for h in bang[0] if len(h) >= n}
    return token.lower() in bang[n]


def _gia_tri_chuoi(v: dict):
    if "stringValue" in v:
        yield v["stringValue"]
    for x in v.get("arrayValue", {}).get("values", []):
        yield from _gia_tri_chuoi(x)
    for kv in v.get("kvlistValue", {}).get("values", []):
        yield from _gia_tri_chuoi(kv.get("value", {}))


def _doc_jaeger(goc: str) -> list[dict]:
    q = urllib.parse.urlencode({"query.service_name": DICH_VU, "query.start_time_min": "2026-12-01T00:00:00Z",
                                "query.start_time_max": "2027-06-01T00:00:00Z", "query.num_traces": "5000"})
    with urllib.request.urlopen(f"{goc}/api/v3/traces?{q}", timeout=60) as r:
        return json.loads(r.read().decode("utf-8")).get("result", {}).get("resourceSpans", [])


def kiem_trace(goc: str) -> int:
    if not goc.startswith(("http://127.0.0.1", "http://localhost")):
        raise SystemExit("✗ --jaeger chỉ nhận địa chỉ trên máy (http://127.0.0.1… hoặc http://localhost…)")
    try:
        rs = _doc_jaeger(goc)
    except OSError as e:
        print(f"✗ Không đọc được Jaeger ở {goc} ({e}).\n  Bật: docker compose -f ha-tang/docker-compose.yml --profile trace up -d\n"
              "  Gửi trace: python3 scripts/xuat_trace.py --gui http://127.0.0.1:4318/v1/traces")
        return 2
    span_id, trace_id, khoa_tho, ten_tho = set(), set(), set(), False
    bam_tran, nguoi = set(), set()
    bang = _bam_tran()
    for r in rs:
        thuoc_tinh = [("resource", a) for a in r.get("resource", {}).get("attributes", [])]
        for ss in r.get("scopeSpans", []):
            for s in ss.get("spans", []):
                span_id.add((s.get("traceId"), s.get("spanId")))
                trace_id.add(s.get("traceId"))
                if MA_KH.search(s.get("name", "")):
                    ten_tho = True
                thuoc_tinh += [("span", a) for a in s.get("attributes", [])]
                for ev in s.get("events", []):
                    thuoc_tinh += [("event", a) for a in ev.get("attributes", [])]
        for _, a in thuoc_tinh:
            for chuoi in _gia_tri_chuoi(a.get("value", {})):
                if MA_KH.search(chuoi):
                    khoa_tho.add(a["key"])
                if any(_la_bam_tran(t, bang) for t in HEX.findall(chuoi)):
                    bam_tran.add(a["key"])
                if a["key"] == "caseco.nguoi_hoi":
                    nguoi.add(chuoi)
    if not span_id:
        print(f"✗ Jaeger chưa có trace nào của {DICH_VU}. Gửi: python3 scripts/xuat_trace.py --gui http://127.0.0.1:4318/v1/traces")
        return 2
    mong_doi = None
    if TRACE_FILE.exists():
        d = json.loads(TRACE_FILE.read_text(encoding="utf-8"))
        mong_doi = sum(len(ss["spans"]) for r in d["resourceSpans"] for ss in r["scopeSpans"])
    du_span = mong_doi is None or len(span_id) >= mong_doi
    dat = du_span and not khoa_tho and not ten_tho and not bam_tran
    noi_duoc = len(nguoi) > 1

    print(f"Jaeger {goc}: {len(trace_id)} trace, {len(span_id)} span"
          + (f" (tệp xuất có {mong_doi} span)" if mong_doi is not None else ""))
    print(f"  {'✓' if du_span else '✗'} không mất span")
    print(f"  {'✓' if not (khoa_tho or ten_tho) else '✗'} không còn mã khách thô"
          + (f"; còn ở: {', '.join(sorted(khoa_tho))}{' + tên span' if ten_tho else ''}" if khoa_tho or ten_tho else ""))
    print(f"  {'✓' if not bam_tran else '✗'} không có băm trần dò ngược được"
          + (f"; ở: {', '.join(sorted(bam_tran))}" if bam_tran else ""))
    print(f"  · caseco.nguoi_hoi {'còn' if noi_duoc else 'không còn'} nối được các lượt của cùng một người "
          "(ghi lựa chọn và lý do vào hàng D của ngay-13/cong-nghe.csv)")
    p = _ghi("trace.json", {
        "thoi_diem": datetime.now(timezone.utc).isoformat(timespec="seconds"), "jaeger": goc,
        "so_trace": len(trace_id), "so_span": len(span_id), "so_span_tep_xuat": mong_doi,
        "khoa_con_ma_kh_tho": sorted(khoa_tho) + (["<ten span>"] if ten_tho else []),
        "khoa_bam_tran": sorted(bam_tran), "con_noi_duoc_nguoi_hoi": noi_duoc,
        "sha256_otel_collector_yaml": _sha256(CAU_HINH_COLLECTOR), "dat": dat})
    print(f"\n{'ĐẠT' if dat else 'CHƯA ĐẠT'} H1. Bằng chứng: {p.relative_to(GOC)}")
    return 0 if dat else 1


# ---------------------------------------------------------------- H2: Presidio

def _doc_nhan() -> tuple[list[dict], bool]:
    tap = [json.loads(d) for d in (GOC / "cong-nghe" / "nhan-pii.jsonl").read_text(encoding="utf-8").splitlines()
           if d.strip()]
    cua_nhom = [d for d in tap if not d.get("vi_du")]
    return (cua_nhom, True) if cua_nhom else (tap, False)


def _vi_tri(cau: str, gia_tri: str) -> list[tuple[int, int]]:
    ra, i = [], cau.find(gia_tri)
    while gia_tri and i >= 0:
        ra.append((i, i + len(gia_tri)))
        i = cau.find(gia_tri, i + 1)
    return ra


def do_presidio(tap: list[dict], them: list[dict] | None, giu: list[str] | None = None) -> dict:
    import cong_pii as cp
    theo_loai: dict[str, dict[str, int]] = {}
    lot = sach_bi_che = 0
    for d in tap:
        nhan = [(p["loai"], s, e) for p in d.get("pii", []) for s, e in _vi_tri(d["cau"], p["gia_tri"])]
        phat_hien = cp.phan_tich(d["cau"], them, giu)
        for loai, s, e in nhan:
            o = theo_loai.setdefault(loai, {"nhan": 0, "bat": 0, "phat_hien": 0, "dung": 0})
            o["nhan"] += 1
            o["bat"] += any(p["loai"] == loai and p["start"] < e and s < p["end"] for p in phat_hien)
        for p in phat_hien:
            o = theo_loai.setdefault(p["loai"], {"nhan": 0, "bat": 0, "phat_hien": 0, "dung": 0})
            o["phat_hien"] += 1
            o["dung"] += any(loai == p["loai"] and p["start"] < e and s < p["end"] for loai, s, e in nhan)
        da_che = cp.an_danh(d["cau"], phat_hien) if phat_hien else d["cau"]
        sach_bi_che += not d.get("pii") and da_che != d["cau"]
        lot += sum(1 for p in d.get("pii", []) if p["gia_tri"] and p["gia_tri"] in da_che)
    for o in theo_loai.values():
        o["recall"] = round(o["bat"] / o["nhan"], 3) if o["nhan"] else None
        o["precision"] = round(o["dung"] / o["phat_hien"], 3) if o["phat_hien"] else None
    tong_nhan = sum(len(d.get("pii", [])) for d in tap)
    so_sach = sum(1 for d in tap if not d.get("pii"))
    return {"theo_loai": theo_loai, "gia_tri_lot_qua_cong": lot, "tong_gia_tri_nhan": tong_nhan,
            "cau_khong_pii_bi_che": sach_bi_che, "so_cau_khong_pii": so_sach}


def _in_bang(ten: str, kq: dict) -> None:
    print(f"\n{ten}")
    print(f"  {'loại':<9}{'nhãn':>6}{'bắt':>6}{'recall':>8}{'phát hiện':>11}{'đúng':>6}{'precision':>11}")
    for loai, o in sorted(kq["theo_loai"].items()):
        f = lambda x: "-" if x is None else f"{x:.2f}"  # noqa: E731
        print(f"  {loai:<9}{o['nhan']:>6}{o['bat']:>6}{f(o['recall']):>8}{o['phat_hien']:>11}{o['dung']:>6}{f(o['precision']):>11}")
    print(f"  giá trị đã gắn nhãn còn nguyên sau cổng: {kq['gia_tri_lot_qua_cong']}/{kq['tong_gia_tri_nhan']}")
    print(f"  câu không có dữ liệu cá nhân mà vẫn bị che: {kq['cau_khong_pii_bi_che']}/{kq['so_cau_khong_pii']}")


def kiem_pii() -> int:
    sys.path.insert(0, str(THU_MUC))
    import cong_pii as cp
    tap, cua_nhom = _doc_nhan()
    if not cua_nhom:
        print("· cong-nghe/nhan-pii.jsonl chưa có câu nào của nhóm (T1); tạm đo trên các dòng mẫu, không tính điểm.")
    them, giu = cp.doc_nhan_dien(), cp.doc_loai_giu()
    goc = do_presidio(tap, None)
    _in_bang("Presidio, chỉ bộ nhận diện có sẵn", goc)
    nhom = do_presidio(tap, them, giu) if them else None
    if nhom:
        _in_bang(f"Presidio + {len(them)} bộ nhận diện của nhóm (ha-tang/nhan-dien-vn.json)"
                 + (f", chỉ giữ loại có sẵn: {', '.join(giu) or 'không'}" if giu is not None else ""), nhom)
    else:
        print("\n· ha-tang/nhan-dien-vn.json chưa có bộ nhận diện nào của nhóm (TODO H2).")
    dat = bool(cua_nhom and nhom and nhom["gia_tri_lot_qua_cong"] < goc["gia_tri_lot_qua_cong"])
    p = _ghi("presidio.json", {
        "thoi_diem": datetime.now(timezone.utc).isoformat(timespec="seconds"), "so_cau": len(tap),
        "tap_cua_nhom": cua_nhom, "so_bo_nhan_dien_nhom": len(them), "giu_loai_co_san": giu, "chi_presidio": goc, "co_bo_cua_nhom": nhom,
        "sha256_nhan_dien_vn_json": _sha256(cp.NHAN_DIEN), "dat": dat})
    print(f"\n{'ĐẠT' if dat else 'CHƯA ĐẠT'} H2 (cần tập nhãn của nhóm, và bộ nhận diện của nhóm làm giảm số giá trị lọt qua cổng)."
          f" Bằng chứng: {p.relative_to(GOC)}")
    return 0 if dat else 1


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--trace", action="store_true", help="H1: kiểm trace trong Jaeger")
    ap.add_argument("--pii", action="store_true", help="H2: đo Presidio trên tập nhãn")
    ap.add_argument("--jaeger", default="http://127.0.0.1:16686")
    a = ap.parse_args()
    if not (a.trace or a.pii):
        ap.print_help()
        return 2
    ma = 0
    if a.trace:
        ma = max(ma, kiem_trace(a.jaeger))
    if a.pii:
        ma = max(ma, kiem_pii())
    return ma


if __name__ == "__main__":
    sys.exit(main())
