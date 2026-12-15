"""Bài E · Kê khai thành phần AI (ML-BOM) và chấm độ đầy đủ (TODO T11–T12).

CycloneDX là chuẩn kê khai thành phần phần mềm của OWASP; từ bản 1.5 có loại thành phần ``machine-learning-model`` kèm
``modelCard``. Công cụ như cdxgen (chế độ AI/ML-BOM) hay OWASP AIBOM Generator tự điền cho mô hình công khai trên
Hugging Face. NovaLM là mô hình hư cấu của một nhà cung cấp đóng, nên không công cụ nào điền thay được: nhóm phải tự điền
``cong-nghe/novalm-mlbom.json`` từ những gì CaseCo thật sự biết (hợp đồng, nhật ký thay đổi, cấu hình, kho tri thức).

Quy tắc điền: điều gì CaseCo không có nguồn để biết thì ghi đúng chuỗi ``KHONG_RO``, không bịa. Chuỗi ``KHONG_RO`` tính là
thiếu khi chấm, và chính danh sách thiếu là kết quả đáng giá: đó là những câu phải hỏi nhà cung cấp.

    python3 cong-nghe/kiem_bom.py                         # chấm cong-nghe/novalm-mlbom.json
    python3 cong-nghe/kiem_bom.py --bom KHAC.json         # chấm một BOM khác, ví dụ BOM cdxgen sinh cho capstone (T11)"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BOM = Path(__file__).resolve().parent / "novalm-mlbom.json"
KHONG_RO = "KHONG_RO"

# 11 đường dẫn trọng yếu cho bên đi thuê mô hình (10 đường dẫn vào NovaLM + dependencies), tổng trọng số = 100.
# Ưu tiên trọng số cao (15) cho phiên bản mô hình, tập dữ liệu huấn luyện và chỉ số định lượng vì quyết định trực tiếp
# khả năng tái hiện kiểm thử, đánh giá bản quyền/thiên lệch và tuân thủ Điều 28 Luật 134/2025/QH15.
TRONG_SO: dict[str, float] = {
    "components.0.version": 15,
    "components.0.modelCard.modelParameters.datasets": 15,
    "components.0.modelCard.quantitativeAnalysis.performanceMetrics": 15,
    "components.0.modelCard.considerations.technicalLimitations": 10,
    "components.0.modelCard.considerations.fairnessAssessments": 10,
    "components.0.modelCard.considerations.ethicalConsiderations": 10,
    "components.0.modelCard.modelParameters.architectureFamily": 5,
    "components.0.supplier.name": 5,
    "components.0.modelCard.modelParameters.task": 5,
    "components.0.modelCard.modelParameters.inputs": 5,
    "dependencies": 5,
}


def lay(bom, duong_dan: str):
    """Có sẵn. Lấy giá trị theo đường dẫn; không có thì trả None."""
    x = bom
    for k in duong_dan.split("."):
        if isinstance(x, list) and k.isdigit() and int(k) < len(x):
            x = x[int(k)]
        elif isinstance(x, dict) and k in x:
            x = x[k]
        else:
            return None
    return x


def co_gia_tri(x) -> bool:
    """Có sẵn. Một trường "có" khi không phải None, chuỗi rỗng, KHONG_RO, danh sách rỗng hay dict rỗng."""
    if x is None or x == "" or x == KHONG_RO:
        return False
    if isinstance(x, (list, dict)) and not x:
        return False
    return True


def diem_day_du(bom: dict, trong_so: dict[str, float] | None = None) -> tuple[float, list[str]]:
    """Trả về (điểm từ 0 tới 100, danh sách đường dẫn còn thiếu theo thứ tự trọng số giảm dần).
    Điểm = tổng trọng số của các đường dẫn ``co_gia_tri``, làm tròn một chữ số. ``trong_so`` None thì dùng TRONG_SO."""
    bang = TRONG_SO if trong_so is None else trong_so
    tong = 0.0
    thieu: list[tuple[float, str]] = []
    for duong_dan, trong in bang.items():
        if co_gia_tri(lay(bom, duong_dan)):
            tong += float(trong)
        else:
            thieu.append((float(trong), duong_dan))
    thieu.sort(key=lambda item: -item[0])
    return round(tong, 1), [d for _, d in thieu]


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bom", default=str(BOM))
    a = ap.parse_args()
    bom = json.loads(Path(a.bom).read_text(encoding="utf-8"))
    diem, thieu = diem_day_du(bom)
    print(f"Độ đầy đủ: {diem}/100")
    for d in thieu:
        print(f"  thiếu ({TRONG_SO.get(d, 0):g}) {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
