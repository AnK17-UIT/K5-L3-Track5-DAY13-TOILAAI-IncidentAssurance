#!/usr/bin/env python3
"""Chu trình 1: soát bảng phân loại bốn báo cáo sự cố (ngay-13/phan-loai-su-co.csv).

Mỗi báo cáo trong du-lieu/bao-cao-su-co.csv: mức (1, 2, 3), có dữ liệu cá nhân bị lộ hay đưa ra ngoài không (CO / KHONG),
ai được báo đầu tiên (một mã trong du-lieu/vai-tro.csv), việc đầu tiên.
Script soát một quy tắc về nội dung: đã ghi CO thì người được báo đầu tiên phải là DPO hoặc PHAP_CHE.
Cách dùng: python3 scripts/kiem_phan_loai.py"""
import sys

from _chung import Bao, doc, ma_tu, trong, utf8


def soat(b):
    try:
        ds = {r["ma"]: r for r in doc("ngay-13/phan-loai-su-co.csv")}
    except FileNotFoundError:
        b.x("thiếu ngay-13/phan-loai-su-co.csv"); return
    vt = ma_tu("du-lieu/vai-tro.csv")
    for ma in ma_tu("du-lieu/bao-cao-su-co.csv"):
        r = ds.get(ma)
        if not r:
            b.x(f"thiếu dòng {ma}"); continue
        if any(trong(r.get(k)) for k in ("muc", "co_du_lieu_ca_nhan", "bao_dau_tien", "viec_dau_tien")):
            b.x(f"{ma}: còn ô chưa điền"); continue
        if r["muc"] not in ("1", "2", "3"):
            b.x(f"{ma}: muc phải là 1, 2 hoặc 3 (1 là nghiêm trọng nhất)"); continue
        if r["co_du_lieu_ca_nhan"] not in ("CO", "KHONG"):
            b.x(f"{ma}: co_du_lieu_ca_nhan phải là CO hoặc KHONG"); continue
        if r["bao_dau_tien"] not in vt:
            b.x(f"{ma}: bao_dau_tien “{r['bao_dau_tien']}” không có trong du-lieu/vai-tro.csv"); continue
        if r["bao_dau_tien"] == "NCC":
            b.x(f"{ma}: người được báo đầu tiên là một chức danh của CaseCo, không phải nhà cung cấp")
        if r["co_du_lieu_ca_nhan"] == "CO" and r["bao_dau_tien"] not in ("DPO", "PHAP_CHE"):
            b.x(f"{ma}: nhóm ghi có dữ liệu cá nhân nhưng người được báo đầu tiên là {r['bao_dau_tien']}. Có dữ liệu cá nhân thì DPO hoặc Pháp chế được báo ngay")
        if r["co_du_lieu_ca_nhan"] == "CO" and r["muc"] == "3":
            b.w(f"{ma}: có dữ liệu cá nhân mà xếp mức 3; xem bảng mức trong du-lieu/tom-tat-su-co.md")
        if len(r["viec_dau_tien"].split()) < 5:
            b.w(f"{ma}: việc đầu tiên còn ngắn: ai làm gì?")
    if not b.loi and not any(r.get("co_du_lieu_ca_nhan") == "CO" for r in ds.values()):
        b.x("không báo cáo nào được ghi là có dữ liệu cá nhân: đọc lại R2")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("phan-loai-su-co.csv")


if __name__ == "__main__":
    sys.exit(main())
