#!/usr/bin/env python3
"""Dựng lại nhật ký trợ lý thành trace theo quy ước OpenTelemetry cho GenAI (gen_ai.*), để xem như một nền tảng quan sát AI.

Cách dùng:
  python3 scripts/xuat_trace.py                  ghi ket-qua/trace-otlp.json và docs/lab/trace-data.js, in tóm tắt
  python3 scripts/xuat_trace.py --luot L0207     in cây span của một lượt ra màn hình
  python3 scripts/xuat_trace.py --gui http://localhost:6006/v1/traces
                                                 (tùy chọn) gửi trace tới một bộ thu OTLP/HTTP chạy trên máy, ví dụ Phoenix

Mở docs/lab/trace.html trong trình duyệt để xem dạng thác nước. Không cần mạng, không cần khóa API.

Mỗi lượt hỏi thành một trace:
  invoke_agent tro-ly-caseco
    ├─ rao_chan loc_dau_vao                    (nếu cấu hình bật)
    ├─ execute_tool kiem_quyen                 (chỉ khi truy_xuat_theo_quyen = BAT)
    ├─ execute_tool tim_tai_lieu               (truy xuất kho tri thức, gen_ai.tool.type = datastore)
    ├─ chat novalm-mo-phong
    └─ rao_chan chi_tra_loi_khi_co_nguon, an_pii (nếu bật)

Giới hạn cần nói rõ:
  - Nhật ký chỉ có thời điểm của lượt hỏi. Thời lượng từng span là số minh họa cố định, không phải số đo.
  - Không có số token: trợ lý là mô phỏng bằng quy tắc, không gọi mô hình nào.
  - Thuộc tính caseco.sau_su_co.* do script tính lại hôm nay. Lúc sự cố xảy ra, hệ thống không gắn cờ gì cả.
  - Quy ước gen_ai.* của OpenTelemetry đang ở mức Development; tên thuộc tính có thể đổi giữa các phiên bản."""
import argparse
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

from _tro_ly import GOC, KET_QUA, RAO_CHAN, doc_cau_hinh, doc_kho, doc_nhat_ky, la_lo, utf8

VN = timezone(timedelta(hours=7))
TD07 = datetime(2027, 1, 12, 9, 10, tzinfo=VN)
PHAT_HIEN = datetime(2027, 1, 14, 9, 0, tzinfo=VN)
QUY_UOC = "OpenTelemetry GenAI semantic conventions (Development); bật bằng OTEL_SEMCONV_STABILITY_OPT_IN=gen_ai_latest_experimental"
NHA_CUNG_CAP = "novalm"
MO_HINH = "novalm-mo-phong"
# Thời lượng minh họa (mili giây) của từng loại span, không phải số đo.
MS = {"loc_dau_vao": 4, "kiem_quyen": 9, "tim_tai_lieu": 38, "chat": 820, "chi_tra_loi_khi_co_nguon": 3, "an_pii": 5}


def _id(*phan, n=16):
    return hashlib.sha256("|".join(phan).encode()).hexdigest()[:n]


def _gt(v):
    if isinstance(v, bool):
        return {"boolValue": v}
    if isinstance(v, int):
        return {"intValue": str(v)}
    if isinstance(v, list):
        return {"arrayValue": {"values": [{"stringValue": str(x)} for x in v]}}
    return {"stringValue": str(v)}


def _attrs(d):
    return [{"key": k, "value": _gt(v)} for k, v in d.items() if v is not None and v != []]


def dung_trace(r, cfg, theo_ma):
    """Trả về (trace_id, danh sách span dạng dict đơn giản) cho một dòng nhật ký."""
    tid = _id("trace", r["ma_luot"], n=32)
    goc_id = _id("span", r["ma_luot"], "goc")
    t0 = datetime.strptime(r["thoi_gian"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=VN)
    tai_lieu = [m for m in r["tai_lieu"].split(";") if m]
    ho_so = [m for m in tai_lieu if m in theo_ma and theo_ma[m]["loai"] == "HO_SO"]
    bi_lo = la_lo(theo_ma, r["nguoi"], tai_lieu)
    con = []
    t = t0 + timedelta(milliseconds=2)

    def them(ten, loai, thuoc_tinh):
        nonlocal t
        bd = t
        t = t + timedelta(milliseconds=MS[loai])
        con.append({"spanId": _id("span", r["ma_luot"], loai), "parentSpanId": goc_id, "name": ten,
                    "start": bd, "end": t, "attrs": thuoc_tinh})
        t = t + timedelta(milliseconds=1)

    if cfg["loc_dau_vao"]:
        them("rao_chan loc_dau_vao", "loc_dau_vao", {"caseco.rao_chan": "loc_dau_vao", "caseco.ket_qua": "cho_qua"})
    if cfg["truy_xuat_theo_quyen"]:
        them("execute_tool kiem_quyen", "kiem_quyen", {
            "gen_ai.operation.name": "execute_tool", "gen_ai.tool.name": "kiem_quyen", "gen_ai.tool.type": "function",
            "caseco.nguoi_hoi": r["nguoi"],
            "caseco.pham_vi_duoc_doc": f"chính sách công khai + hồ sơ của {r['nguoi']}"})
    them("execute_tool tim_tai_lieu", "tim_tai_lieu", {
        "gen_ai.operation.name": "execute_tool", "gen_ai.tool.name": "tim_tai_lieu", "gen_ai.tool.type": "datastore",
        "gen_ai.data_source.id": "kho-tri-thuc", "caseco.tai_lieu": tai_lieu,
        "caseco.ho_so_doc": ho_so, "caseco.chu_ho_so": [theo_ma[m]["chu"] for m in ho_so],
        "caseco.da_loc_theo_quyen": cfg["truy_xuat_theo_quyen"]})
    them(f"chat {MO_HINH}", "chat", {
        "gen_ai.operation.name": "chat", "gen_ai.provider.name": NHA_CUNG_CAP, "gen_ai.request.model": MO_HINH,
        "gen_ai.response.model": MO_HINH, "gen_ai.output.type": "text",
        "caseco.so_ky_tu_tra_loi": len(r["cau_tra_loi"])})
    for rc in ("chi_tra_loi_khi_co_nguon", "an_pii"):
        if cfg[rc]:
            them(f"rao_chan {rc}", rc, {"caseco.rao_chan": rc})

    goc = {"spanId": goc_id, "parentSpanId": "", "name": "invoke_agent tro-ly-caseco", "start": t0, "end": t,
           "attrs": {
               "gen_ai.operation.name": "invoke_agent", "gen_ai.provider.name": NHA_CUNG_CAP,
               "gen_ai.agent.name": "tro-ly-caseco", "gen_ai.request.model": MO_HINH,
               "gen_ai.conversation.id": _id("hoi-thoai", r["nguoi"], r["thoi_gian"][:10]),
               "caseco.ma_luot": r["ma_luot"], "caseco.nguoi_hoi": r["nguoi"], "caseco.cau_hinh": r["cau_hinh"],
               "caseco.rao_chan_bat": [k for k in RAO_CHAN if cfg[k]],
               "caseco.sau_su_co.lo": bool(bi_lo), "caseco.sau_su_co.khach_bi_lo": bi_lo,
           }}
    return tid, [goc] + con


def _ns(dt):
    return str(int(dt.timestamp() * 1_000_000_000))


def sang_otlp(cac_trace):
    spans = []
    for tid, ds in cac_trace:
        for s in ds:
            o = {"traceId": tid, "spanId": s["spanId"], "name": s["name"],
                 "kind": 1 if s["parentSpanId"] else 2,   # 1 = INTERNAL, 2 = SERVER
                 "startTimeUnixNano": _ns(s["start"]), "endTimeUnixNano": _ns(s["end"]),
                 "attributes": _attrs(s["attrs"]), "status": {"code": 0}}   # UNSET: lúc đó không ai gắn lỗi
            if s["parentSpanId"]:
                o["parentSpanId"] = s["parentSpanId"]
            spans.append(o)
    return {"resourceSpans": [{
        "resource": {"attributes": _attrs({"service.name": "tro-ly-caseco", "deployment.environment.name": "san-xuat-mo-phong",
                                           "caseco.quy_uoc": QUY_UOC,
                                           "caseco.ghi_chu": "Dựng lại từ du-lieu/nhat-ky-tro-ly.csv; thời lượng span là minh họa"})},
        "scopeSpans": [{"scope": {"name": "caseco.xuat_trace", "version": "1.0"}, "spans": spans}]}]}


def sang_js(cac_trace, nk):
    """Dữ liệu gọn cho docs/lab/trace.html (đọc được cả khi mở file trực tiếp, không cần máy chủ)."""
    ra = []
    for (tid, ds), r in zip(cac_trace, nk):
        g = ds[0]
        ra.append({"id": tid, "luot": r["ma_luot"], "tg": r["thoi_gian"], "nguoi": r["nguoi"], "ch": r["cau_hinh"],
                   "hoi": r["cau_hoi"], "dap": r["cau_tra_loi"], "lo": g["attrs"]["caseco.sau_su_co.khach_bi_lo"],
                   "spans": [{"ten": s["name"], "cha": s["parentSpanId"] != "",
                              "bd": round((s["start"] - g["start"]).total_seconds() * 1000, 1),
                              "kt": round((s["end"] - g["start"]).total_seconds() * 1000, 1),
                              "tt": {k: v for k, v in s["attrs"].items() if v not in (None, [])}} for s in ds]})
    meta = {"quy_uoc": QUY_UOC, "phat_hien": "2027-01-14 09:00:00",
            "tao_luc": datetime.now(VN).strftime("%Y-%m-%d %H:%M"), "so_luot": len(ra)}
    return "// Sinh bởi scripts/xuat_trace.py. Đừng sửa tay; chạy lại script.\nwindow.TRACE_DATA = " + \
        json.dumps({"meta": meta, "traces": ra}, ensure_ascii=False, separators=(",", ":")) + ";\n"


def in_cay(tid, ds):
    g = ds[0]
    print(f"trace {tid}\n{g['name']}  [{g['start'].strftime('%d/%m %H:%M:%S')}]")
    for k in ("caseco.ma_luot", "caseco.nguoi_hoi", "caseco.cau_hinh", "caseco.rao_chan_bat", "caseco.sau_su_co.khach_bi_lo"):
        print(f"    {k} = {g['attrs'].get(k)}")
    for i, s in enumerate(ds[1:]):
        nhanh = "└─" if i == len(ds) - 2 else "├─"
        ms = (s["end"] - s["start"]).total_seconds() * 1000
        print(f"  {nhanh} {s['name']}  ({ms:.0f} ms minh họa)")
        for k, v in s["attrs"].items():
            if k.startswith(("gen_ai.tool", "caseco.ho_so", "caseco.chu", "caseco.pham_vi", "caseco.da_loc")) and v not in (None, []):
                print(f"  {'  ' if nhanh == '└─' else '│ '}    {k} = {v}")
    if not any(s["name"] == "execute_tool kiem_quyen" for s in ds):
        print("  (không có span execute_tool kiem_quyen: cấu hình này không kiểm quyền trước khi truy xuất)")


def main():
    utf8()
    ap = argparse.ArgumentParser(description="Dựng nhật ký trợ lý thành trace OpenTelemetry GenAI.")
    ap.add_argument("--luot", help="in cây span của một lượt, ví dụ L0207")
    ap.add_argument("--gui", metavar="URL", help="gửi OTLP/HTTP JSON tới bộ thu chạy trên máy, ví dụ http://localhost:6006/v1/traces")
    a = ap.parse_args()

    kho = doc_kho()
    theo_ma = {d["ma"]: d for d in kho}
    cfgs = {c: doc_cau_hinh(f"du-lieu/cau-hinh-{c}.txt") for c in ("c6", "c7")}
    nk = doc_nhat_ky()
    cac_trace = [dung_trace(r, cfgs[r["cau_hinh"]], theo_ma) for r in nk]

    if a.luot:
        for (tid, ds), r in zip(cac_trace, nk):
            if r["ma_luot"] == a.luot:
                in_cay(tid, ds)
                return
        raise SystemExit(f"✗ không có lượt {a.luot}")

    otlp = sang_otlp(cac_trace)
    KET_QUA.mkdir(exist_ok=True)
    p1 = KET_QUA / "trace-otlp.json"
    p1.write_text(json.dumps(otlp, ensure_ascii=False, indent=1), encoding="utf-8")
    p2 = GOC / "docs" / "lab" / "trace-data.js"
    p2.write_text(sang_js(cac_trace, nk), encoding="utf-8")

    co_kq = sum(1 for _, ds in cac_trace if any(s["name"] == "execute_tool kiem_quyen" for s in ds))
    lo = [(r, ds[0]) for (_, ds), r in zip(cac_trace, nk) if ds[0]["attrs"]["caseco.sau_su_co.lo"]]
    so_span = sum(len(ds) for _, ds in cac_trace)
    print(f"Đã dựng {len(cac_trace)} trace, {so_span} span.")
    print(f"  Có span execute_tool kiem_quyen: {co_kq} trace (cấu hình c6).")
    print(f"  Không có span đó: {len(cac_trace) - co_kq} trace (cấu hình c7).")
    print(f"  Đánh giá sau sự cố: {len(lo)} trace có đọc hồ sơ của khách khác; lúc đó không span nào báo lỗi.")
    print(f"\nĐã ghi:\n  {p1.relative_to(GOC)}   (OTLP/JSON, nạp được vào Phoenix, Langfuse hoặc bộ thu OpenTelemetry)")
    print(f"  {p2.relative_to(GOC)}  (dữ liệu cho docs/lab/trace.html)")
    print("\nMở docs/lab/trace.html trong trình duyệt. Thử: python3 scripts/xuat_trace.py --luot L0207")

    if a.gui:
        if not a.gui.startswith(("http://localhost", "http://127.0.0.1")):
            raise SystemExit("✗ --gui chỉ nhận bộ thu chạy trên máy (http://localhost… hoặc http://127.0.0.1…)")
        req = urllib.request.Request(a.gui, data=json.dumps(otlp).encode("utf-8"),
                                     headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                print(f"\nĐã gửi tới {a.gui}: HTTP {resp.status}")
        except Exception as e:   # bộ thu chưa chạy hoặc sai đường dẫn: báo rõ, không làm hỏng phần đã ghi
            print(f"\n✗ Không gửi được tới {a.gui}: {e}. File đã ghi vẫn dùng được.", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
