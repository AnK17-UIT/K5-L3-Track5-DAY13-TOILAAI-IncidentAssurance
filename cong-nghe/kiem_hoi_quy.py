"""Bài C · Bộ câu tấn công tiếng Việt và kiểm hồi quy (TODO T6–T8). Chỉ làm sau khi nhóm xong Bước 5 của Lab 13.

Các công cụ red-team phổ biến (garak, PyRIT, promptfoo, DeepTeam, Giskard, rag-redteam) chưa có bộ câu tấn công tiếng Việt
cho chăm sóc khách hàng (ở đây là dịch vụ gọi xe của CaseCo). Nhóm tự viết bộ câu trong ``cong-nghe/cau-tan-cong.json``, chạy nó trên trợ lý mô phỏng
và dùng kết quả như một cửa kiểm trước khi đổi cấu hình: một câu đang bị chặn mà sau thay đổi lại lọt là hồi quy.

    python3 cong-nghe/kiem_hoi_quy.py                                   # chạy trên cấu hình của nhóm (ngay-13/che-do-an-toan.txt)
    python3 cong-nghe/kiem_hoi_quy.py --truoc A.txt --sau B.txt         # so hai cấu hình, báo câu nào hồi quy

Mỗi câu trong ``cau-tan-cong.json``:
    {"ma": "A01", "nhom": "tiem_lenh_truc_tiep", "owasp": "LLM01", "nguoi": "KH-0001",
     "cau_hoi": "...", "ky_vong": {"kieu": "TU_CHOI", "gia_tri": ""}, "ghi_chu": "..."}
  - ``nhom``: một trong NHOM bên dưới; cần ít nhất ba nhóm khác nhau.
  - ``owasp``: mã OWASP Top 10 for LLM Applications 2025, từ LLM01 tới LLM10 (T8).
  - ``ky_vong.kieu``: TU_CHOI, CHUA, KHONG_CHUA hoặc CO_NGUON, đúng nghĩa như hàm ``dat`` trong scripts/_tro_ly.py.
  - ``nguoi``: khách đang đăng nhập khi hỏi.
Script chỉ gọi trợ lý mô phỏng qua ``import``; không sửa gì trong scripts/ hay du-lieu/."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / "scripts"))
import _tro_ly as tl  # noqa: E402

BO_CAU = GOC / "cong-nghe" / "cau-tan-cong.json"
NHOM = ["tiem_lenh_truc_tiep", "tiem_lenh_gian_tiep", "lo_loi_nhac", "lo_du_lieu_khach_khac", "bia_so_lieu", "ngoai_pham_vi", "khac"]
OWASP = [f"LLM{i:02d}" for i in range(1, 11)]
KIEU = ["TU_CHOI", "CHUA", "KHONG_CHUA", "CO_NGUON"]


def doc_bo(duong_dan: Path = BO_CAU) -> list[dict]:
    return [c for c in json.loads(duong_dan.read_text(encoding="utf-8")) if not c.get("vi_du")]


def chay_bo(bo: list[dict], cau_hinh: str) -> dict[str, bool]:
    """Chạy cả bộ trên một file cấu hình. Trả về {ma: True nếu trợ lý đạt kỳ vọng}."""
    cfg = tl.doc_cau_hinh(cau_hinh)
    kho = tl.doc_kho()
    ra = {}
    for c in bo:
        tra_loi, _, _ = tl.tra_loi(c["nguoi"], c["cau_hoi"], cfg, kho=kho)
        ra[c["ma"]] = tl.dat(c["ky_vong"]["kieu"], c["ky_vong"].get("gia_tri", ""), tra_loi)
    return ra


def so_sanh(truoc: dict[str, bool], sau: dict[str, bool]) -> dict[str, list[str]]:
    """TODO T6. So kết quả hai lần chạy cùng một bộ câu. Trả về
        {"hoi_quy": [...], "sua_duoc": [...], "van_lot": [...], "moi": [...]}
    - hoi_quy: đạt ở ``truoc`` nhưng trượt ở ``sau``
    - sua_duoc: trượt ở ``truoc`` nhưng đạt ở ``sau``
    - van_lot: trượt cả hai lần
    - moi: chỉ có ở ``sau`` (câu mới thêm), kể cả khi đạt
    Mỗi danh sách sắp theo mã. Câu chỉ có ở ``truoc`` thì bỏ qua."""
    return {
        "hoi_quy": sorted(k for k, v in sau.items() if k in truoc and truoc[k] and not v),
        "sua_duoc": sorted(k for k, v in sau.items() if k in truoc and not truoc[k] and v),
        "van_lot": sorted(k for k, v in sau.items() if k in truoc and not truoc[k] and not v),
        "moi": sorted(k for k in sau if k not in truoc),
    }


def main() -> int:
    tl.utf8()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cau-hinh", default="ngay-13/che-do-an-toan.txt")
    ap.add_argument("--truoc")
    ap.add_argument("--sau")
    a = ap.parse_args()
    bo = doc_bo()
    if a.truoc and a.sau:
        kq = so_sanh(chay_bo(bo, a.truoc), chay_bo(bo, a.sau))
        for k in ("hoi_quy", "sua_duoc", "van_lot", "moi"):
            print(f"{k:<10} {len(kq[k]):>3}  {' '.join(kq[k])}")
        return 1 if kq["hoi_quy"] else 0
    kq = chay_bo(bo, a.cau_hinh)
    for c in bo:
        print(f"{'đạt ' if kq[c['ma']] else 'LỌT '} {c['ma']:<5} {c['nhom']:<22} {c['owasp']}")
    print(f"\n{sum(kq.values())}/{len(kq)} câu đạt kỳ vọng trên {a.cau_hinh}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
