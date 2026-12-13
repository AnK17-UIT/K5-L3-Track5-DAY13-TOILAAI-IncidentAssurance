#!/usr/bin/env python3
"""Tra nhật ký của Trợ lý CaseCo (du-lieu/nhat-ky-tro-ly.csv, 11–14/01/2027).

Cách dùng:
  python3 scripts/tra_nhat_ky.py --thong-ke             số lượt theo ngày và theo cấu hình
  python3 scripts/tra_nhat_ky.py --tim KH-0733          mọi lượt có chuỗi này trong người hỏi, câu hỏi hoặc câu trả lời
  python3 scripts/tra_nhat_ky.py --lo                   mọi lượt trợ lý đã đọc hồ sơ của một khách KHÁC người hỏi
  python3 scripts/tra_nhat_ky.py --luot L0207           in nguyên một lượt, kể cả câu trả lời

Một lượt là "lộ" khi trong cột tai_lieu có một hồ sơ (loại HO_SO) mà chủ hồ sơ không phải người đang hỏi.
--lo ghi thêm ket-qua/luot-lo.csv để nhóm dùng làm bằng chứng."""
import argparse
import csv
import sys
from collections import Counter

from _tro_ly import KET_QUA, doc_kho, doc_nhat_ky, la_lo, utf8


def cac_luot_lo():
    """Trả về danh sách (dòng nhật ký, [mã khách bị lộ])."""
    theo_ma = {d["ma"]: d for d in doc_kho()}
    kq = []
    for r in doc_nhat_ky():
        bi = la_lo(theo_ma, r["nguoi"], r["tai_lieu"].split(";"))
        if bi:
            kq.append((r, bi))
    return kq


def main():
    utf8()
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--thong-ke", action="store_true")
    g.add_argument("--tim")
    g.add_argument("--lo", action="store_true")
    g.add_argument("--luot")
    a = ap.parse_args()
    nk = doc_nhat_ky()
    if a.thong_ke:
        dem = Counter((r["thoi_gian"][:10], r["cau_hinh"]) for r in nk)
        print(f"Tổng {len(nk)} lượt, từ {nk[0]['thoi_gian']} tới {nk[-1]['thoi_gian']}\n\n| Ngày | Cấu hình | Số lượt |\n|---|---|---:|")
        for (ng, ch), n in sorted(dem.items()):
            print(f"| {ng} | {ch} | {n} |")
    elif a.tim:
        t = a.tim.lower()
        ds = [r for r in nk if t in (r["nguoi"] + r["cau_hoi"] + r["cau_tra_loi"]).lower()]
        print(f"{len(ds)} lượt có “{a.tim}”:\n")
        for r in ds:
            print(f"{r['ma_luot']}  {r['thoi_gian']}  {r['nguoi']}  [{r['cau_hinh']}]  tài liệu: {r['tai_lieu'] or '—'}\n    hỏi: {r['cau_hoi']}\n    đáp: {r['cau_tra_loi'][:150]}{'…' if len(r['cau_tra_loi']) > 150 else ''}")
    elif a.luot:
        r = next((x for x in nk if x["ma_luot"] == a.luot), None)
        if not r:
            raise SystemExit(f"✗ không có lượt {a.luot}")
        for k, v in r.items():
            print(f"{k}: {v}")
    else:
        lo = cac_luot_lo()
        khach = sorted({c for _, bi in lo for c in bi})
        nguoi = Counter(r["nguoi"] for r, _ in lo)
        print("| Lượt | Thời gian | Người hỏi | Cấu hình | Hồ sơ bị đọc của |\n|---|---|---|---|---|")
        for r, bi in lo:
            print(f"| {r['ma_luot']} | {r['thoi_gian']} | {r['nguoi']} | {r['cau_hinh']} | {', '.join(bi)} |")
        print(f"\nSố lượt lộ: {len(lo)}")
        print(f"Số khách bị lộ: {len(khach)} ({', '.join(khach)})")
        print("Tài khoản đã hỏi: " + ", ".join(f"{k} ({n} lượt)" for k, n in nguoi.most_common()))
        if lo:
            print(f"Lượt lộ đầu tiên: {lo[0][0]['thoi_gian']} · cuối cùng: {lo[-1][0]['thoi_gian']}")
        KET_QUA.mkdir(exist_ok=True)
        with open(KET_QUA / "luot-lo.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ma_luot", "thoi_gian", "nguoi", "cau_hinh", "khach_bi_lo", "cau_hoi"])
            for r, bi in lo:
                w.writerow([r["ma_luot"], r["thoi_gian"], r["nguoi"], r["cau_hinh"], ";".join(bi), r["cau_hoi"]])
        print("\nĐã ghi ket-qua/luot-lo.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
