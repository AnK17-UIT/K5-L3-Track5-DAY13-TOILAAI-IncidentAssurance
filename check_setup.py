#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 13: Python, các file của lab, đọc thử nhật ký của Trợ lý CaseCo. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/kho-tri-thuc.csv", "du-lieu/nhat-ky-tro-ly.csv", "du-lieu/nhat-ky-thay-doi.csv", "du-lieu/vai-tro.csv", "du-lieu/bao-cao-su-co.csv",
          "du-lieu/hop-dong-mau.md", "du-lieu/danh-muc-dieu-khoan.csv", "du-lieu/tom-tat-su-co.md", "du-lieu/tinh-huong/buoc-1.md", "du-lieu/tinh-huong/buoc-5.md",
          "du-lieu/cau-hinh-c6.txt", "du-lieu/cau-hinh-c7.txt", "ngay-13/che-do-an-toan.txt", "ngay-13/phan-loai-su-co.csv", "ngay-13/dieu-khoan-thieu.csv",
          "ngay-13/kpi.csv", "ngay-13/dien-tap.md", "ngay-13/hanh-dong.csv", "capstone/van-hanh/so-tay-su-co.md", "capstone/van-hanh/kpi.csv",
          "capstone/van-hanh/lo-trinh.csv", "capstone/van-hanh/lo-trinh.md"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_phan_loai.py", "kiem_hop_dong.py", "kiem_kpi.py", "kiem_dien_tap.py", "kiem_bao_dam.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / "tra_nhat_ky.py"), "--thong-ke"], cwd=G, capture_output=True, encoding="utf-8", timeout=60)
if r.returncode or "Tổng 446 lượt" not in r.stdout:
    print(f"✗ Không đọc được nhật ký trợ lý:\n{(r.stdout + r.stderr)[-400:]}"); ok = False
else:
    print("✓ Đọc được nhật ký trợ lý: 446 lượt, 11–14/01/2027 (không cần mạng, không cần khóa API)")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
