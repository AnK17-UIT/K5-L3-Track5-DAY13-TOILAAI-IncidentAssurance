#!/usr/bin/env python3
"""In tình huống của một bước diễn tập (du-lieu/tinh-huong/buoc-N.md).

Cách dùng: python3 scripts/dien_tap.py --buoc 1      (1 tới 5; mỗi bước 10 phút, mở đúng giờ theo đồng hồ của lớp)"""
import argparse

from _tro_ly import GOC, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", type=int, required=True, choices=range(1, 6))
    a = ap.parse_args()
    print((GOC / "du-lieu" / "tinh-huong" / f"buoc-{a.buoc}.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
