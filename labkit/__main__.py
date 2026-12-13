"""``python3 -m labkit [--truoc-buoi | --capstone | --cong-nghe] [ĐƯỜNG_DẪN]``: kiểm hình thức bài Ngày 13 trước khi đẩy lên fork.

``--truoc-buoi``: trước 12:00 ngày học, chu trình 3, gói vận hành và ``bao-ve.md`` mục 1–3.
Không cờ: cuối Lab 13, các bài làm trên lớp. ``--capstone``: trước 23:59, toàn bộ.
``--cong-nghe``: trước 23:59, năm bài trong ``cong-nghe/`` và ``ngay-13/cong-nghe.csv`` (chấm riêng 20 điểm).

Chỉ soát hình thức: đủ file, giá trị hợp lệ, script chạy không lỗi, không còn ô "…". Nội dung đúng hay sai do giảng viên chấm."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


class KQ:
    def __init__(self):
        self.loi, self.canh_bao, self.dat = [], [], []


def chay(g: Path, script: str, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(g / "scripts" / script), *args],
                       cwd=g, capture_output=True, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout + r.stderr


def dong_loi(out: str, n=3):
    ds = [d.strip() for d in out.splitlines() if d.strip().startswith("✗")]
    return "; ".join(d[2:] for d in ds[:n]) + (f"; … và {len(ds) - n} lỗi khác" if len(ds) > n else "")


def kiem_script(g, k, script, ten, ok_msg, *args):
    ma, out = chay(g, script, *args)
    if "Traceback" in out:
        k.loi.append(f"{ten}: script {script} lỗi khi chạy; chạy riêng để xem chi tiết")
    elif ma:
        k.loi.append(f"{ten}: {dong_loi(out) or 'chạy python3 scripts/' + script + ' để xem'}")
    else:
        k.dat.append(ok_msg)
    return out


def kiem_trong(g: Path, k: KQ, rel: str):
    p = g / rel
    if not p.is_file():
        k.loi.append(f"thiếu {rel}")
        return
    # Dòng trích dẫn (">") là hướng dẫn của mẫu, có thể nhắc tới "…"; không tính là ô trống.
    s = "\n".join(d for d in p.read_text(encoding="utf-8").splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>|Điền ở Ngày (?:[1-9]|1[0-3])\b", s))
    if n:
        k.loi.append(f"{rel}: còn {n} chỗ chưa điền (…, <...> hoặc 'Điền ở Ngày')")
    else:
        k.dat.append(f"{rel}: đã điền đủ")


def kiem_charter(g: Path, k: KQ, ten="Bảo đảm và sự cố"):
    p = g / "capstone/van-hanh/charter-v0.md"
    if not p.is_file():
        k.loi.append("thiếu capstone/van-hanh/charter-v0.md")
        return
    s = p.read_text(encoding="utf-8")
    a = s.find("## " + ten)
    if a < 0:
        k.loi.append(f"charter-v0.md thiếu mục '{ten}'")
        return
    b = s.find("\n## ", a + 3)
    doan = "\n".join(d for d in s[a:b if b > 0 else None].splitlines() if not d.lstrip().startswith(">"))
    if re.search(r"Điền ở Ngày|…|<\.\.\.>|<link ", doan):
        k.loi.append(f"charter-v0.md: mục '{ten}' chưa điền xong")
    else:
        k.dat.append(f"charter-v0.md: mục '{ten}' đã điền")


def kiem_bao_ve(g: Path, k: KQ, den_muc: int):
    rel = "capstone/bao-ve/bao-ve.md"
    p = g / rel
    if not p.is_file():
        k.loi.append(f"thiếu {rel}")
        return
    s = p.read_text(encoding="utf-8")
    thieu = [n for n in range(1, den_muc + 1) if not re.search(rf"^## {n}\. ", s, re.M)]
    if thieu:
        k.loi.append(f"{rel} thiếu mục " + ", ".join(map(str, thieu)))
        return
    if den_muc < 5:
        m = re.search(rf"^## {den_muc + 1}\. ", s, re.M)
        if m:
            s = s[:m.start()]
    s = "\n".join(d for d in s.splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>", s))
    pham_vi = f"mục 1–{den_muc}" if den_muc < 5 else "toàn bộ"
    if n:
        k.loi.append(f"{rel} ({pham_vi}): còn {n} chỗ chưa điền")
    else:
        k.dat.append(f"{rel} ({pham_vi}): đã điền đủ")


def kiem_cong_nghe(g: Path, k: KQ, bat_buoc: bool):
    """Chạy bộ tự chấm năm bài công nghệ. bat_buoc=False chỉ ghi cảnh báo (dùng trong --capstone)."""
    p = g / "cong-nghe" / "kiem_cong_nghe.py"
    if not p.is_file():
        (k.loi if bat_buoc else k.canh_bao).append("thiếu cong-nghe/kiem_cong_nghe.py")
        return
    r = subprocess.run([sys.executable, "-X", "utf8", str(p), "--nghiem"],
                       cwd=g, capture_output=True, encoding="utf-8", timeout=120)
    out = r.stdout + r.stderr
    m = re.search(r"Phần tự chấm: ([\d.,]+)/10", out)
    diem = f"tự chấm {m.group(1)}/10" if m else "không đọc được điểm"
    if "Traceback" in out and not m:
        (k.loi if bat_buoc else k.canh_bao).append("công nghệ: kiem_cong_nghe.py lỗi khi chạy; chạy riêng để xem chi tiết")
    elif r.returncode:
        chua = [d.strip()[2:] for d in out.splitlines() if d.strip().startswith(("✗", "·"))]
        tom = "; ".join(chua[:3]) + (f"; … và {len(chua) - 3} phần khác" if len(chua) > 3 else "")
        (k.loi if bat_buoc else k.canh_bao).append(f"công nghệ ({diem}): {tom or "chạy python3 cong-nghe/kiem_cong_nghe.py để xem"}")
    else:
        k.dat.append(f"công nghệ: năm bài và cong-nghe.csv đủ, {diem}")


def canh_bao(k, out, nhan):
    for d in out.splitlines():
        if d.startswith("! "):
            k.canh_bao.append(f"{nhan}: " + d[2:])


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm hình thức bài Lab Ngày 13.")
    ap.add_argument("path", nargs="?", default=".")
    nhom = ap.add_mutually_exclusive_group()
    nhom.add_argument("--truoc-buoi", action="store_true",
                      help="trước 12:00 ngày học: kpi.csv của chu trình 3, gói vận hành, bao-ve.md mục 1–3")
    nhom.add_argument("--capstone", action="store_true",
                      help="trước 23:59: mọi bài trên lớp, gói bảo đảm, mục Ngày 13 của Charter, toàn bộ bao-ve.md")
    nhom.add_argument("--cong-nghe", action="store_true",
                      help="trước 23:59: năm bài công nghệ bảo đảm trong cong-nghe/ và ngay-13/cong-nghe.csv")
    a = ap.parse_args(argv)
    g = Path(a.path).resolve()
    k = KQ()
    try:
        if a.cong_nghe:
            kiem_cong_nghe(g, k, True)
            return ket_thuc(k, "Sẵn sàng nộp phần công nghệ bảo đảm.")
        if a.truoc_buoi:
            out = kiem_script(g, k, "kiem_kpi.py", "kpi.csv", "kpi.csv: ba chỉ số có mục tiêu và có chủ")
            canh_bao(k, out, "chỉ số")
            out = kiem_script(g, k, "kiem_bao_dam.py", "Gói vận hành", "so-tay-su-co.md, kpi.csv, lo-trinh: đủ")
            canh_bao(k, out, "gói vận hành")
            kiem_bao_ve(g, k, 3)
            return ket_thuc(k, "Sẵn sàng vào buổi.")
        out = kiem_script(g, k, "kiem_phan_loai.py", "phan-loai-su-co.csv", "phan-loai-su-co.csv: bốn báo cáo đã xếp mức và có người được báo")
        canh_bao(k, out, "phân loại")
        out = kiem_script(g, k, "kiem_hop_dong.py", "dieu-khoan-thieu.csv", "dieu-khoan-thieu.csv: ba điều khoản còn thiếu")
        canh_bao(k, out, "hợp đồng")
        out = kiem_script(g, k, "kiem_kpi.py", "kpi.csv", "kpi.csv: ba chỉ số có mục tiêu và có chủ")
        canh_bao(k, out, "chỉ số")
        out = kiem_script(g, k, "kiem_dien_tap.py", "Lab 13", "dien-tap.md, hanh-dong.csv, che-do-an-toan.txt: đủ, khớp nhật ký và ket-qua/")
        canh_bao(k, out, "Lab 13")
        kiem_trong(g, k, "ngay-13/lab-13.md")
        if a.capstone:
            kiem_charter(g, k)
            out = kiem_script(g, k, "kiem_bao_dam.py", "Gói bảo đảm", "so-tay-su-co.md, kpi.csv, lo-trinh: đủ")
            canh_bao(k, out, "gói bảo đảm")
            kiem_bao_ve(g, k, 5)
            kiem_cong_nghe(g, k, False)
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as e:
        k.loi.append(f"Không chạy được bước kiểm tra: {e}")
    return ket_thuc(k, "Sẵn sàng nộp" + (" cả phần capstone." if a.capstone else "."))


def ket_thuc(k: KQ, thong_diep: str) -> int:
    for s in k.dat:
        print("  ✓ " + s)
    for s in k.canh_bao:
        print("  ! " + s)
    for s in k.loi:
        print("  ✗ " + s)
    if k.loi:
        print(f"\nChưa đủ: {len(k.loi)} lỗi hình thức.")
        return 1
    print("\n" + thong_diep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
