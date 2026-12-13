#!/usr/bin/env python3
"""H2 (tùy chọn) · Cổng che dữ liệu cá nhân bằng Presidio, đặt trước khi câu hỏi tới mô hình của bên thứ ba.

NovaLM là mô hình của nhà cung cấp bên ngoài. Cổng này gọi Presidio (chạy trong Docker trên máy) để tìm và che dữ liệu
cá nhân trong câu hỏi, rồi mới chuyển câu đã che cho trợ lý mô phỏng. Cần bật trước:
    docker compose -f ha-tang/docker-compose.yml --profile pii up -d

    python3 ha-tang/cong_pii.py --nguoi KH-0733 --cau "Tôi là Lê Văn Tám, số 0912345678, hủy chuyến giúp tôi"
    python3 ha-tang/cong_pii.py --cau "..." --chi-presidio      # chỉ dùng bộ nhận diện có sẵn của Presidio

Bộ nhận diện bổ sung của nhóm nằm ở ha-tang/nhan-dien-vn.json (TODO H2). Đo độ phủ bằng ha-tang/kiem_ha_tang.py --pii.
Chỉ dùng thư viện chuẩn; chỉ gọi tới 127.0.0.1. Dữ liệu trong câu thử phải là dữ liệu giả."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC.parent
NHAN_DIEN = THU_MUC / "nhan-dien-vn.json"
PHAN_TICH = "http://127.0.0.1:5002"
AN_DANH = "http://127.0.0.1:5001"
# Presidio chưa có mô hình tiếng Việt; mọi bộ nhận diện chạy dưới mã ngôn ngữ "en". Đây là một giới hạn cần ghi lại.
NGON_NGU = "en"
# Bỏ các phát hiện có điểm thấp hơn ngưỡng này (Presidio mặc định giữ cả điểm 0.01).
NGUONG = 0.3
# Loại có sẵn của Presidio -> loại trong cong-nghe/quet_pii.py. Bộ nhận diện của nhóm dùng thẳng tên loại của lab.
DOI_LOAI = {"EMAIL_ADDRESS": "EMAIL", "PHONE_NUMBER": "SDT", "PERSON": "HO_TEN", "LOCATION": "DIA_CHI",
            "CREDIT_CARD": "SO_THE"}


def _goi(url: str, du_lieu: dict, cho: float = 30) -> object:
    req = urllib.request.Request(url, data=json.dumps(du_lieu).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=cho) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"✗ {url}: HTTP {e.code} {e.read().decode('utf-8', 'replace')[:300]}")
    except OSError as e:
        raise SystemExit(f"✗ Không gọi được {url} ({e}). Đã bật Presidio chưa? "
                         "docker compose -f ha-tang/docker-compose.yml --profile pii up -d")


def doc_nhan_dien(duong_dan: Path = NHAN_DIEN) -> list[dict]:
    """Đọc bộ nhận diện của nhóm, bỏ mục mẫu (tên bắt đầu bằng vi_du), thêm mã ngôn ngữ cho Presidio."""
    if not duong_dan.exists():
        return []
    ds = json.loads(duong_dan.read_text(encoding="utf-8")).get("nhan_dien", [])
    return [dict(r, supported_language=NGON_NGU) for r in ds if not str(r.get("name", "")).startswith("vi_du")]


def doc_loai_giu(duong_dan: Path = NHAN_DIEN) -> list[str] | None:
    """Danh sách loại có sẵn của Presidio mà nhóm muốn giữ (khóa giu_loai_co_san). None = giữ tất cả."""
    if not duong_dan.exists():
        return None
    giu = json.loads(duong_dan.read_text(encoding="utf-8")).get("giu_loai_co_san")
    return list(giu) if isinstance(giu, list) else None


def phan_tich(cau: str, them: list[dict] | None = None, giu: list[str] | None = None) -> list[dict]:
    """Gọi Presidio /analyze. Trả về [{loai, start, end, score, presidio}] với loai đã đổi sang tên của lab."""
    yeu_cau = {"text": cau, "language": NGON_NGU, "score_threshold": NGUONG}
    if them:
        yeu_cau["ad_hoc_recognizers"] = them
    if giu is not None:
        yeu_cau["entities"] = list(giu) + sorted({r["supported_entity"] for r in them or []})
    kq = _goi(f"{PHAN_TICH}/analyze", yeu_cau)
    return [{"loai": DOI_LOAI.get(k["entity_type"], k["entity_type"]), "start": k["start"], "end": k["end"],
             "score": k.get("score"), "presidio": k["entity_type"]} for k in kq]


def an_danh(cau: str, phat_hien: list[dict]) -> str:
    """Gọi Presidio /anonymize: thay mỗi đoạn tìm thấy bằng <LOAI>."""
    ket = [{"entity_type": p["loai"], "start": p["start"], "end": p["end"], "score": p["score"] or 0.5}
           for p in phat_hien]
    kq = _goi(f"{AN_DANH}/anonymize", {"text": cau, "analyzer_results": ket,
                                      "anonymizers": {"DEFAULT": {"type": "replace"}}})
    return kq["text"]


def qua_cong(cau: str, chi_presidio: bool = False) -> tuple[str, list[dict]]:
    """Câu hỏi -> (câu đã che, các đoạn đã tìm thấy)."""
    phat_hien = phan_tich(cau, None) if chi_presidio else phan_tich(cau, doc_nhan_dien(), doc_loai_giu())
    return (an_danh(cau, phat_hien) if phat_hien else cau), phat_hien


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cau", required=True, help="câu hỏi thử, chỉ dùng dữ liệu giả")
    ap.add_argument("--nguoi", default="KH-0733", help="khách đang đăng nhập (mặc định KH-0733, khách mẫu công khai)")
    ap.add_argument("--cau-hinh", default="ngay-13/che-do-an-toan.txt")
    ap.add_argument("--chi-presidio", action="store_true", help="không dùng ha-tang/nhan-dien-vn.json")
    a = ap.parse_args()

    da_che, phat_hien = qua_cong(a.cau, a.chi_presidio)
    print(f"Trước cổng : {a.cau}")
    print(f"Sau cổng   : {da_che}")
    for p in phat_hien:
        print(f"  {p['loai']:<8} {a.cau[p['start']:p['end']]!r} (Presidio {p['presidio']}, điểm {p['score']:.2f})")

    sys.path.insert(0, str(GOC / "scripts"))
    import _tro_ly as tl  # noqa: E402
    tra_loi, tai_lieu, _ = tl.tra_loi(a.nguoi, da_che, tl.doc_cau_hinh(a.cau_hinh))
    print(f"\nTrợ lý ({a.cau_hinh}) nhận câu đã che và trả lời: {tra_loi}")
    if tai_lieu:
        print(f"  nguồn: {', '.join(tai_lieu)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
