#!/usr/bin/env python3
"""Chu trình 3: soát ba chỉ số quản trị (ngay-13/kpi.csv).

Mỗi chỉ số: tên, công thức, mục tiêu bằng số, tần suất, chủ (mã trong du-lieu/vai-tro.csv), nguồn dữ liệu.
Script soát hình thức: mục tiêu có số, chủ là một chức danh của CaseCo có quyền, tên không dùng từ mơ hồ.
Nó không biết chỉ số có đáng đo hay không; đó là việc của nhóm và giảng viên.
Cách dùng: python3 scripts/kiem_kpi.py"""
import re
import sys

from _chung import CHU_SU_CO, MO_HO, NHOM_KPI, Bao, doc, ma_tu, trong, utf8

COT = ["ten", "cong_thuc", "muc_tieu", "tan_suat", "chu", "nguon_du_lieu"]


def soat_kpi(b, rel, toi_thieu, toi_da=None, co_nhom=False):
    """Soát một file chỉ số. Trả về danh sách dòng hợp lệ."""
    ten_file = rel.split("/")[-1] if rel.startswith("ngay-13") else rel
    try:
        ds = [r for r in doc(rel) if not all(trong(v) for v in r.values())]
    except FileNotFoundError:
        b.x(f"thiếu {rel}"); return []
    vt = ma_tu("du-lieu/vai-tro.csv")
    ok = []
    for i, r in enumerate(ds, 1):
        nhan = f"{ten_file} dòng {i}"
        if any(trong(r.get(k)) for k in COT + (["nhom"] if co_nhom else [])):
            b.x(f"{nhan}: còn ô chưa điền"); continue
        if co_nhom and r["nhom"] not in NHOM_KPI:
            b.x(f"{nhan}: nhom phải là một trong {', '.join(sorted(NHOM_KPI))}"); continue
        if not re.search(r"\d", r["muc_tieu"]):
            b.x(f"{nhan} (“{r['ten']}”): mục tiêu phải có con số"); continue
        if r["chu"] not in vt:
            b.x(f"{nhan}: chủ “{r['chu']}” không có trong du-lieu/vai-tro.csv"); continue
        if r["chu"] not in CHU_SU_CO:
            b.x(f"{nhan}: {r['chu']} không đứng tên chỉ số được. Chủ là một chức danh của CaseCo, không phải nhóm phát triển, nhà cung cấp hay một tập thể"); continue
        if MO_HO.search(r["ten"]):
            b.w(f"{nhan}: tên chỉ số có từ không đo được (“{MO_HO.search(r['ten']).group(0)}”)")
        if not re.search(r"/|%|số|tỷ lệ|thời gian|trung vị|trung bình", r["cong_thuc"], re.I):
            b.w(f"{nhan}: công thức chưa cho biết đếm gì chia cho gì")
        if not re.search(r"ngày|tuần|tháng|quý|năm", r["tan_suat"], re.I):
            b.w(f"{nhan}: tần suất nên là ngày, tuần, tháng hoặc quý")
        ok.append(r)
    if len(ok) < toi_thieu:
        b.x(f"{ten_file}: cần ít nhất {toi_thieu} chỉ số hợp lệ (đang có {len(ok)})")
    if toi_da and len(ds) > toi_da:
        b.w(f"{ten_file}: {len(ds)} chỉ số; hơn {toi_da} thì không ai đọc hết")
    if len({r["ten"].lower() for r in ok}) < len(ok):
        b.x(f"{ten_file}: có chỉ số trùng tên")
    return ok


def main():
    utf8()
    b = Bao()
    soat_kpi(b, "ngay-13/kpi.csv", 3)
    return b.ket("kpi.csv")


if __name__ == "__main__":
    sys.exit(main())
