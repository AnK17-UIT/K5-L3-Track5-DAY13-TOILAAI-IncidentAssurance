#!/usr/bin/env python3
"""Capstone Ngày 13: soát gói bảo đảm (capstone/van-hanh/so-tay-su-co.md, kpi.csv, lo-trinh.csv, lo-trinh.md).

Soát hình thức: sổ tay đủ sáu mục; 8 tới 10 chỉ số thuộc ít nhất bốn nhóm; lộ trình đủ bốn quý, mỗi việc có chủ và kết quả đo được.
Ba điều về nội dung script có soát:
  - mục Thông báo của sổ tay nêu thời hạn 72 giờ
  - chỉ huy sự cố không phải Data Engineering, IT hay nhóm phát triển
  - mức trưởng thành mục tiêu cao hơn mức hiện tại; hơn một bậc trong 12 tháng thì cảnh báo
Cách dùng: python3 scripts/kiem_bao_dam.py"""
import re
import sys

from _chung import CHU_SU_CO, GOC, Bao, doc, gach, la_custodian, ma_tu, muc, trong, utf8
from kiem_kpi import soat_kpi

MUC = ["1. Mức sự cố", "2. Vai trò", "3. Ba mươi phút đầu", "4. Thông báo", "5. Bằng chứng", "6. Sau sự cố"]


def soat_so_tay(b):
    p = GOC / "capstone/van-hanh/so-tay-su-co.md"
    if not p.is_file():
        b.x("thiếu capstone/van-hanh/so-tay-su-co.md"); return
    s = p.read_text(encoding="utf-8")
    d = {}
    for m in MUC:
        d[m] = muc(s, m)
        if d[m] is None:
            b.x(f"so-tay-su-co.md thiếu mục '{m}'")
        elif "…" in d[m] or len(d[m].split()) < 8:
            b.x(f"so-tay-su-co.md: mục '{m}' chưa điền xong")
    if b.loi:
        return
    ch = gach(d[MUC[1]], "Chỉ huy sự cố")
    if la_custodian(ch) or re.search(r"nhóm phát triển|nhà cung cấp", ch, re.I):
        b.x(f"so-tay-su-co.md: chỉ huy sự cố “{ch}”. Chỉ huy không phải Data Engineering, IT, nhóm phát triển hay nhà cung cấp")
    if not re.search(r"thay|vắng|dự phòng|phó", ch, re.I):
        b.w("so-tay-su-co.md: chưa nói ai thay chỉ huy khi vắng. Sự cố không chờ giờ hành chính")
    if len(re.findall(r"^\s*-\s+\S", d[MUC[2]], re.M)) < 4:
        b.x("so-tay-su-co.md: mục 3 cần ít nhất bốn việc")
    if not re.search(r"tắt|an toàn|khoanh", d[MUC[2]], re.I):
        b.x("so-tay-su-co.md: ba mươi phút đầu chưa có việc khoanh vùng")
    if not re.search(r"72", d[MUC[3]]):
        b.x("so-tay-su-co.md: mục Thông báo chưa nêu thời hạn 72 giờ kể từ khi phát hiện")
    if not re.search(r"nhật ký|log", d[MUC[4]], re.I):
        b.w("so-tay-su-co.md: mục Bằng chứng chưa nói tới nhật ký")
    if not re.search(r"\d", d[MUC[5]]):
        b.w("so-tay-su-co.md: mục Sau sự cố chưa có thời hạn họp rút kinh nghiệm")


def soat_lo_trinh(b, kpi):
    vt = ma_tu("du-lieu/vai-tro.csv")
    try:
        ds = [r for r in doc("capstone/van-hanh/lo-trinh.csv") if not all(trong(r.get(k)) for k in ("viec", "chu", "ket_qua_do_duoc"))]
    except FileNotFoundError:
        b.x("thiếu capstone/van-hanh/lo-trinh.csv"); return
    ok = []
    for i, r in enumerate(ds, 1):
        if any(trong(r.get(k)) for k in ("quy", "viec", "chu", "ket_qua_do_duoc")):
            b.x(f"lo-trinh.csv dòng {i}: còn ô chưa điền"); continue
        if r["quy"] not in ("Q1", "Q2", "Q3", "Q4"):
            b.x(f"lo-trinh.csv dòng {i}: quy phải là Q1, Q2, Q3 hoặc Q4"); continue
        if r["chu"] not in vt or r["chu"] not in CHU_SU_CO:
            b.x(f"lo-trinh.csv dòng {i}: chủ phải là một chức danh của CaseCo có quyền (mã trong du-lieu/vai-tro.csv, không phải NHOM_PT, NCC hay một tập thể)"); continue
        if not re.search(r"\d", r["ket_qua_do_duoc"]):
            b.w(f"lo-trinh.csv dòng {i}: kết quả chưa có con số; cuối quý nhìn vào đâu để biết đã xong?")
        ok.append(r)
    thieu = [q for q in ("Q1", "Q2", "Q3", "Q4") if q not in {r["quy"] for r in ok}]
    if thieu:
        b.x(f"lo-trinh.csv: chưa có việc hợp lệ cho {', '.join(thieu)}")
    if len(ok) < 6:
        b.x(f"lo-trinh.csv: cần ít nhất 6 việc (đang có {len(ok)})")
    ten = {r["ten"].lower() for r in kpi}
    if ok and kpi and not any((r.get("kpi_lien_quan") or "").lower() in ten for r in ok):
        b.w("lo-trinh.csv: không việc nào gắn với một chỉ số trong kpi.csv (cột kpi_lien_quan ghi đúng tên chỉ số)")
    p = GOC / "capstone/van-hanh/lo-trinh.md"
    if not p.is_file():
        b.x("thiếu capstone/van-hanh/lo-trinh.md"); return
    s = "\n".join(x for x in p.read_text(encoding="utf-8").splitlines() if not x.lstrip().startswith(">"))
    ht, mt = gach(s, "Mức trưởng thành hiện tại"), gach(s, "Mức mục tiêu")
    if not ht or not mt or not gach(s, "Bằng chứng") or not gach(s, "Ba việc"):
        b.x("lo-trinh.md: còn dòng chưa điền"); return
    a, c = re.search(r"[1-5]", ht), re.search(r"[1-5]", mt)
    if not a or not c:
        b.x("lo-trinh.md: mức trưởng thành ghi bằng số 1 tới 5")
    elif int(c.group(0)) <= int(a.group(0)):
        b.x("lo-trinh.md: mức mục tiêu phải cao hơn mức hiện tại")
    elif int(c.group(0)) - int(a.group(0)) > 1:
        b.w("lo-trinh.md: tăng hơn một bậc trưởng thành trong 12 tháng. Ủy ban sẽ hỏi bằng chứng nào cho thấy làm được")


def main():
    utf8()
    b = Bao()
    soat_so_tay(b)
    kpi = soat_kpi(b, "capstone/van-hanh/kpi.csv", 8, 10, co_nhom=True)
    if kpi and len({r["nhom"] for r in kpi}) < 4:
        b.x(f"capstone/van-hanh/kpi.csv: chỉ số mới thuộc {len({r['nhom'] for r in kpi})} nhóm; cần ít nhất 4 trong 5 nhóm (DU_LIEU, AI, SU_CO, BEN_THU_BA, CON_NGUOI)")
    soat_lo_trinh(b, kpi)
    return b.ket("Gói bảo đảm")


if __name__ == "__main__":
    sys.exit(main())
