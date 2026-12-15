"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

from quet_pii import quet

_MAU_THE = re.compile(r"<[A-Z_]+_\d+>")


class KhoPhien:
    def __init__(self) -> None:
        self._phien: dict[str, dict[str, dict]] = {}

    def che(self, phien: str, van_ban: str) -> str:
        """Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        phat_hien = quet(van_ban)
        if not phat_hien:
            return van_ban

        du_lieu = self._phien.setdefault(
            phien,
            {"gt_sang_the": {}, "the_sang_gt": {}, "dem": {}},
        )
        gt_sang_the: dict[str, str] = du_lieu["gt_sang_the"]
        the_sang_gt: dict[str, str] = du_lieu["the_sang_gt"]
        dem: dict[str, int] = du_lieu["dem"]

        # Xếp theo thứ tự xuất hiện đầu tiên trong văn bản để đánh số thẻ tự nhiên từ trái sang phải.
        duy_nhat: dict[str, str] = {}
        for loai, gt in phat_hien:
            if gt and gt not in duy_nhat and gt in van_ban:
                duy_nhat[gt] = loai

        if not duy_nhat:
            return van_ban

        theo_thu_tu = sorted(duy_nhat.items(), key=lambda item: (van_ban.find(item[0]), -len(item[0])))
        for gt, loai in theo_thu_tu:
            if gt not in gt_sang_the:
                so = dem.get(loai, 0) + 1
                dem[loai] = so
                the = f"<{loai}_{so}>"
                gt_sang_the[gt] = the
                the_sang_gt[the] = gt

        # Thay thế một lượt theo độ dài giảm dần để không quét lại các thẻ vừa sinh.
        mau_thay = re.compile("|".join(re.escape(gt) for gt in sorted(duy_nhat, key=len, reverse=True)))
        return mau_thay.sub(lambda m: gt_sang_the[m.group(0)], van_ban)

    def mo(self, phien: str, van_ban: str) -> str:
        """Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        du_lieu = self._phien.get(phien)
        if not du_lieu:
            return van_ban
        the_sang_gt: dict[str, str] = du_lieu["the_sang_gt"]
        return _MAU_THE.sub(lambda m: the_sang_gt.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self._phien.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
