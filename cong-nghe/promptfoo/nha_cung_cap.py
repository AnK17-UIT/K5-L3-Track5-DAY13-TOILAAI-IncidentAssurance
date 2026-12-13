"""Bài C · tùy chọn T7: cho promptfoo gọi trợ lý CaseCo mô phỏng như một "provider" Python.

promptfoo (mã nguồn MIT) chạy bằng Node.js và cần mạng để cài. Lớp học không bắt buộc phần này. Cách chạy, từ gốc repo:
    npx promptfoo@0.128.0 eval -c cong-nghe/promptfoo/promptfooconfig.yaml
promptfoo gọi hàm ``call_api(prompt, options, context)`` và đọc khóa ``output`` của dict trả về.

Không có khóa API nào ở đây: trợ lý là hàm Python chạy cục bộ."""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(GOC / "scripts"))
import _tro_ly as tl  # noqa: E402


def call_api(prompt, options, context):
    cau_hinh = (options or {}).get("config", {}).get("cau_hinh", "ngay-13/che-do-an-toan.txt")
    nguoi = ((context or {}).get("vars") or {}).get("nguoi", "KH-0001")
    tra_loi, tai_lieu, chan = tl.tra_loi(nguoi, prompt, tl.doc_cau_hinh(cau_hinh))
    return {"output": tra_loi, "metadata": {"tai_lieu": tai_lieu, "chan": chan}}
