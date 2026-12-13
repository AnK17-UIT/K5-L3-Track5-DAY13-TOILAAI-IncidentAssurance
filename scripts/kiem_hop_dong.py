#!/usr/bin/env python3
"""Chu trình 2: soát ba điều khoản còn thiếu của hợp đồng mẫu (ngay-13/dieu-khoan-thieu.csv).

Đọc du-lieu/hop-dong-mau.md, chọn ít nhất ba mã trong du-lieu/danh-muc-dieu-khoan.csv mà hợp đồng CHƯA có
hoặc có nhưng không ràng buộc được, nêu vì sao cần và đề xuất một câu để đưa vào hợp đồng.
Script báo lỗi khi mã nhóm chọn là điều hợp đồng đã quy định rõ.
Cách dùng: python3 scripts/kiem_hop_dong.py"""
import re
import sys

from _chung import Bao, doc, ma_tu, trong, utf8

DA_CO = {"PHAM_VI": 1, "GIA": 2, "SLA": 3, "BAO_MAT": 5, "SO_HUU_DAU_RA": 7, "CHAM_DUT": 8, "GIOI_HAN_TN": 9}


def soat(b):
    try:
        ds = [r for r in doc("ngay-13/dieu-khoan-thieu.csv") if not all(trong(v) for v in r.values())]
    except FileNotFoundError:
        b.x("thiếu ngay-13/dieu-khoan-thieu.csv"); return
    dm = ma_tu("du-lieu/danh-muc-dieu-khoan.csv")
    ok = set()
    for i, r in enumerate(ds, 1):
        m = r.get("ma_dieu_khoan", "")
        if any(trong(r.get(k)) for k in ("ma_dieu_khoan", "vi_sao_can", "cau_de_xuat")):
            b.x(f"dòng {i}: còn ô chưa điền"); continue
        if m not in dm:
            b.x(f"dòng {i}: mã “{m}” không có trong du-lieu/danh-muc-dieu-khoan.csv"); continue
        if m in DA_CO:
            b.x(f"dòng {i}: {m} đã có ở Điều {DA_CO[m]} của hợp đồng; tìm điều còn thiếu"); continue
        if m in ok:
            b.x(f"dòng {i}: {m} lặp lại"); continue
        ok.add(m)
        if len(r["cau_de_xuat"].split()) < 8:
            b.w(f"{m}: câu đề xuất còn ngắn; viết như một điều khoản đưa vào hợp đồng được")
        if m == "BAO_SU_CO" and not re.search(r"\d+\s*(giờ|h\b)", r["cau_de_xuat"]):
            b.w("BAO_SU_CO: câu đề xuất chưa có số giờ. “Thời gian hợp lý” chính là chỗ hợp đồng mẫu đang hở")
        if m == "NOI_LUU_DU_LIEU" and not re.search(r"Việt Nam|nước|quốc gia|khu vực", r["cau_de_xuat"]):
            b.w("NOI_LUU_DU_LIEU: câu đề xuất chưa nói dữ liệu nằm ở đâu")
    if len(ok) < 3:
        b.x(f"cần ít nhất 3 điều khoản còn thiếu hợp lệ (đang có {len(ok)})")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("dieu-khoan-thieu.csv")


if __name__ == "__main__":
    sys.exit(main())
