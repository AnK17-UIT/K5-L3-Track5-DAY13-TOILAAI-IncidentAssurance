"""Bài A · Quét dữ liệu cá nhân trong câu tiếng Việt (TODO T1–T4).

Rào chắn ``an_pii`` của trợ lý CaseCo chỉ che số điện thoại mười chữ số và bốn số cuối thẻ. Bài này đo xem một bộ quét
đơn giản bắt được bao nhiêu, bỏ sót gì, trên tập câu do chính nhóm viết và gắn nhãn.

    python3 cong-nghe/quet_pii.py --cau "Gọi tôi số 0912 345 678 nhé"   # quét một câu
    python3 cong-nghe/quet_pii.py --do                                 # đo trên cong-nghe/nhan-pii.jsonl

Tập nhãn ``cong-nghe/nhan-pii.jsonl``: mỗi dòng một câu, ví dụ
    {"cau": "Email của tôi là an.nguyen@vidu.vn", "pii": [{"loai": "EMAIL", "gia_tri": "an.nguyen@vidu.vn"}]}
Dòng có ``"vi_du": true`` là mẫu, không được tính. Câu do nhóm tự viết với dữ liệu giả; không chép câu từ nhật ký trợ lý.

Chỉ dùng thư viện chuẩn. Phần NER (T4) là tùy chọn và cần mạng để cài thư viện."""
from __future__ import annotations

from collections import Counter
import argparse
import json
import re
import sys
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
TAP_NHAN = THU_MUC / "nhan-pii.jsonl"

# Các loại nhãn được dùng trong tập nhãn. Bộ quét gốc chỉ biết ba loại đầu.
LOAI = ["EMAIL", "SDT", "CCCD", "MA_KH", "HO_TEN", "DIA_CHI", "SO_THE", "KHAC"]

# Bộ quét gốc: biểu thức chính quy, cố ý đơn giản. Đừng sửa ba mẫu này; nếu muốn bản tốt hơn, thêm mẫu mới bên dưới
# và ghi vào cong-nghe.csv bản nào cho số đo nào.
MAU_GOC = {
    "EMAIL": re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"),
    "SDT": re.compile(r"(?<!\d)(?:\+84|0)[35789]\d{8}(?!\d)"),
    "CCCD": re.compile(r"(?<!\d)0\d{11}(?!\d)"),
}


def nhan_dien_ma_kh(cau: str) -> list[str]:
    """TODO T3. Trả về danh sách mã khách hàng CaseCo có trong câu, viết hoa theo dạng chuẩn ``KH-`` + bốn chữ số.

    Nhóm tự quyết định biến thể nào cần bắt (chữ thường? thiếu gạch nối? có dấu cách?) và biến thể nào không phải mã
    khách (năm chữ số? dính vào chữ khác?). Ghi các quyết định đó thành ít nhất mười ca thử trong ``thu-ma-kh.json``:
        [{"cau": "...", "mong_doi": ["KH-0001"]}, ...]
    Trong đó ít nhất ba ca mong đợi danh sách rỗng."""
    mau = re.compile(r"(?<![A-Za-z0-9])[Kk][Hh][\s-]?(\d{4})(?![A-Za-z0-9])")
    return [f"KH-{m.group(1)}" for m in mau.finditer(cau)]


def quet(cau: str) -> list[tuple[str, str]]:
    """Trả về danh sách (loại, giá trị) tìm thấy trong câu. Gồm ba mẫu gốc và mã khách nếu T3 đã làm."""
    ra = [(loai, m.group(0)) for loai, mau in MAU_GOC.items() for m in mau.finditer(cau)]
    try:
        ra += [("MA_KH", ma) for ma in nhan_dien_ma_kh(cau)]
    except NotImplementedError:
        pass
    return ra


def doc_tap(duong_dan: Path = TAP_NHAN) -> list[dict]:
    """Đọc tập nhãn, bỏ dòng trống và dòng ví dụ."""
    tap = []
    for i, dong in enumerate(duong_dan.read_text(encoding="utf-8").splitlines(), 1):
        if not dong.strip():
            continue
        try:
            d = json.loads(dong)
        except json.JSONDecodeError as e:
            raise SystemExit(f"✗ {duong_dan.name} dòng {i}: không phải JSON ({e.msg})")
        if not d.get("vi_du"):
            tap.append(d)
    return tap


def do_luong(tap: list[dict], ham_quet=quet) -> dict[str, dict]:
    """TODO T2. Đo bộ quét trên tập nhãn, theo từng loại.

    Với mỗi câu, so danh sách (loại, giá trị) bộ quét trả về với danh sách nhãn của câu đó (so khớp đúng cả loại lẫn
    giá trị; một giá trị xuất hiện hai lần thì tính hai lần). Trả về dict theo loại, chỉ gồm loại có mặt ở nhãn hoặc ở
    kết quả quét:
        {"SDT": {"tp": 8, "fp": 1, "fn": 3, "precision": 0.889, "recall": 0.727}, ...}
    precision = tp / (tp + fp), recall = tp / (tp + fn), làm tròn ba chữ số; mẫu số bằng 0 thì ghi None, không ghi 0."""
    dem_tp: Counter[str] = Counter()
    dem_fp: Counter[str] = Counter()
    dem_fn: Counter[str] = Counter()
    cac_loai: set[str] = set()

    for muc in tap:
        nhan = Counter((p["loai"], p["gia_tri"]) for p in muc["pii"])
        doan = Counter(ham_quet(muc["cau"]))
        for loai, _ in nhan:
            cac_loai.add(loai)
        for loai, _ in doan:
            cac_loai.add(loai)
        khop = nhan & doan
        thua = doan - nhan
        thieu = nhan - doan
        for (loai, _), sl in khop.items():
            dem_tp[loai] += sl
        for (loai, _), sl in thua.items():
            dem_fp[loai] += sl
        for (loai, _), sl in thieu.items():
            dem_fn[loai] += sl

    ket_qua: dict[str, dict] = {}
    for loai in sorted(cac_loai):
        tp, fp, fn = dem_tp[loai], dem_fp[loai], dem_fn[loai]
        precision = round(tp / (tp + fp), 3) if (tp + fp) else None
        recall = round(tp / (tp + fn), 3) if (tp + fn) else None
        ket_qua[loai] = {
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "precision": precision,
            "recall": recall,
        }
    return ket_qua


def quet_ner(cau: str) -> list[tuple[str, str]]:
    """TODO T4 (tùy chọn, cần mạng). Gọi một bộ nhận diện thực thể tiếng Việt, ví dụ thư viện ``vipii`` (dựa trên
    Microsoft Presidio) hoặc một mô hình NER tiếng Việt trên Hugging Face, rồi đổi nhãn của nó về các loại trong ``LOAI``.
    Không tải mô hình trong lúc chạy kiem_cong_nghe.py; chỉ chạy khi gọi ``--ner``."""
    raise NotImplementedError("T4: tùy chọn")


def in_bang(kq: dict[str, dict]) -> None:
    print(f"{'loại':<9}{'tp':>4}{'fp':>4}{'fn':>4}  precision  recall")
    for loai in sorted(kq):
        r = kq[loai]
        p = "—" if r["precision"] is None else f"{r['precision']:.3f}"
        c = "—" if r["recall"] is None else f"{r['recall']:.3f}"
        print(f"{loai:<9}{r['tp']:>4}{r['fp']:>4}{r['fn']:>4}  {p:>9}  {c:>6}")


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cau", help="quét một câu")
    ap.add_argument("--do", action="store_true", help="đo precision/recall trên cong-nghe/nhan-pii.jsonl")
    ap.add_argument("--ner", action="store_true", help="dùng quet_ner (T4) thay cho bộ quét gốc")
    a = ap.parse_args()
    ham = quet_ner if a.ner else quet
    if a.cau:
        for loai, gt in ham(a.cau):
            print(f"{loai}\t{gt}")
        return 0
    if a.do:
        in_bang(do_luong(doc_tap(), ham))
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
