"""Hàm dùng chung cho các script kiểm Ngày 13 (chỉ thư viện chuẩn Python)."""
import csv
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent

TUYEN = {
    "TUYEN_1": "Tuyến 1: sở hữu và quản lý rủi ro của hệ thống mình làm ra, dùng",
    "TUYEN_2": "Tuyến 2: chuyên môn, giám sát và thách thức tuyến 1",
    "TUYEN_3": "Tuyến 3: đảm bảo độc lập cho cơ quan quản trị",
    "QUAN_TRI": "Cơ quan quản trị: chịu trách nhiệm cuối cùng, giám sát",
}
CAP = {"CAM": "Bị cấm, từ chối ở bước tiếp nhận", "CAP_3": "Cấp 3, cao", "CAP_2": "Cấp 2, trung bình", "CAP_1": "Cấp 1, thấp"}
QUY_TAC = {"R0", "R1", "R2a", "R2b", "R2c", "R3a", "R3b", "R3c"}
KET_QUA_TIEP_NHAN = {"TIEP_NHAN", "BO_SUNG", "TU_CHOI"}
QUYET_DINH_UB = {"DUYET", "TU_CHOI", "TRA_LAI"}
TRANG_THAI = {"DANG_CHAY", "CHO_PHE_DUYET", "TAM_DUNG", "NGUNG"}
DE_XUAT_UB = {"CHAP_NHAN", "CHAP_NHAN_CO_DIEU_KIEN", "KHONG_CHAP_NHAN"}
# Bằng chứng tối thiểu theo cấp (quy-tac-phan-cap.md, bước 3)
BC_TOI_THIEU = {
    "CAP_3": {"EV-HS", "EV-AIIA", "EV-DS", "EV-KD", "EV-MC", "EV-GS", "EV-CN", "EV-PC"},
    "CAP_2": {"EV-HS", "EV-TDG"},
    "CAP_1": {"EV-HS", "EV-TDG"},
    "CAM": {"EV-HS"},
}
DUYET_TOI_THIEU = {"CAP_3": {"UB_AI"}, "CAP_2": {"RR_AI"}, "CAP_1": {"CHU_HT"}, "CAM": {"RR_AI"}}
THANG_TOI_DA = {"CAP_3": 12, "CAP_2": 24}
CHI_SO = {"DP", "DI", "EO", "EODDS", "PP"}
CACH_GIAM = {"BO_BIEN", "TRONG_SO", "NGUONG_NHOM"}
DE_XUAT = {"DUYET", "DUYET_CO_DIEU_KIEN", "TRA_LAI"}
BAO_VE = {"gioi_tinh", "tuoi", "hon_nhan"}
TU_BAO_VE = re.compile(r"giới tính|\bnữ\b|nam giới|tuổi|hôn nhân|kết hôn|khu vực|tỉnh lân cận|nơi (ở|sống)|điện thoại|iphone|ios|android", re.I)
MUC = ["BINH_THUONG", "CANH_BAO", "DUNG"]
LOAI_TROI = {"ON_DINH", "TROI_DU_LIEU", "TROI_KHAI_NIEM", "TROI_CONG_BANG", "THAY_DOI_KHONG_DUYET"}
HANH_DONG = {"TIEP_TUC", "DIEU_TRA", "HUAN_LUYEN_LAI", "TAM_DUNG", "KHOI_PHUC"}
DUOC_DUNG = {"CHU_HT", "RR_AI", "UB_AI"}          # ai được tạm dừng hay khôi phục mô hình (du-lieu/vai-tro.csv)
DE_XUAT_VD = {"TIEP_TUC", "TIEP_TUC_CO_DIEU_KIEN", "TAM_DUNG", "KHOI_PHUC"}
CONG = ["G1", "G2", "G3", "G4", "G5"]
LOP = ["CONG_KHAI", "NOI_BO", "MAT", "HAN_CHE"]
QD_SU_DUNG = {"DUOC", "KHONG", "CO_DIEU_KIEN"}
LOP_KS = {"LOI_NHAC", "TRUY_XUAT", "DAU_VAO", "DAU_RA"}
RUI_RO_GENAI = {"TIEM_LENH", "LO_LOI_NHAC", "LO_DU_LIEU", "BIA_DAT", "LAC_DE"}
MUC_NGHIEM_TRONG = {"CAO", "TRUNG_BINH", "THAP"}
TRANG_THAI_PH = {"DA_DONG", "CON_MO", "CHAP_NHAN"}
DE_XUAT_GENAI = {"CHO_CHAY", "CHO_CHAY_CO_DIEU_KIEN", "CHUA_CHO_CHAY"}
CHU_GENAI = {"CHU_HT", "CHU_DL", "AN_NINH", "RR_AI", "DPO"}   # ai được đứng tên một phát hiện (du-lieu/vai-tro.csv)
CHU_SU_CO = {"CHU_HT", "CHU_DL", "DPO", "AN_NINH", "RR_AI", "PHAP_CHE", "TRUYEN_THONG"}   # ai được đứng tên một việc hay một chỉ số
CHI_HUY_OK = {"CHU_HT", "AN_NINH", "RR_AI"}                                                  # ai làm chỉ huy sự cố được
NHOM_KPI = {"DU_LIEU", "AI", "SU_CO", "BEN_THU_BA", "CON_NGUOI"}
MO_HO = re.compile(r"\b(tốt|mạnh|hiệu quả|đầy đủ|kịp thời|phù hợp|hợp lý|nâng cao|tăng cường|văn hóa)\b", re.I)
CUSTODIAN = re.compile(r"\b(data engineering|it|phòng it|kỹ thuật|ky thuat|hạ tầng kỹ thuật|team data|data team|nhóm khoa học dữ liệu)\b", re.I)


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def doc(rel):
    p = GOC / rel if not Path(rel).is_absolute() else Path(rel)
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def tach(s):
    return [x.strip() for x in (s or "").split(";") if x.strip()]


def trong(s):
    s = (s or "").strip()
    return not s or s in {"…", "...", "<...>"} or "…" in s


def la_custodian(owner):
    return bool(CUSTODIAN.search(owner or ""))


def ma_tu(rel):
    return {r["ma"]: r for r in doc(rel)}


def thang(s):
    m = re.fullmatch(r"(20\d\d)-(0[1-9]|1[0-2])", s or "")
    return int(m.group(1)) * 12 + int(m.group(2)) if m else None


def muc(van_ban, ten):
    """Lấy nội dung một mục '## ten' trong Markdown (bỏ dòng trích dẫn '>')."""
    a = van_ban.find("## " + ten)
    if a < 0:
        return None
    b = van_ban.find("\n## ", a + 3)
    doan = van_ban[a:b if b > 0 else None].split("\n", 1)
    than = doan[1] if len(doan) > 1 else ""
    return "\n".join(d for d in than.splitlines() if not d.lstrip().startswith(">")).strip()


def dong_gach(doan, nhan):
    """Giá trị sau '- nhan:' trong một đoạn Markdown."""
    m = re.search(r"^\s*-\s*" + re.escape(nhan) + r"\s*:\s*(.*)$", doan or "", re.M)
    return m.group(1).strip() if m else ""


def gach(doan, dau_nhan):
    """Giá trị sau '- dau_nhan…:' (nhãn chỉ cần bắt đầu bằng dau_nhan). Trả về '' nếu chưa điền."""
    m = re.search(r"^\s*-\s*" + re.escape(dau_nhan) + r"[^:\n]*:\s*(.*)$", doan or "", re.M)
    v = m.group(1).strip() if m else ""
    return "" if trong(v) else v


def thoi_diem(s):
    """Đọc '14/01 09:00' (có thể kèm năm) thành (ngày, tháng, giờ, phút), hoặc None."""
    m = re.search(r"(\d{1,2})/(\d{1,2})(?:/\d{4})?\D+(\d{1,2})[:h](\d{2})", s or "")
    return tuple(int(x) for x in m.groups()) if m else None


class Bao:
    def __init__(self):
        self.loi, self.canh_bao = [], []

    def x(self, s):
        self.loi.append(s)

    def w(self, s):
        self.canh_bao.append(s)

    def ket(self, ten):
        for s in self.canh_bao:
            print("! " + s)
        for s in self.loi:
            print("✗ " + s)
        if self.loi:
            print(f"\n{ten}: {len(self.loi)} lỗi hình thức cần sửa.")
            return 1
        print(f"\n{ten}: không còn lỗi hình thức." + (f" Có {len(self.canh_bao)} điểm nên xem lại (!)." if self.canh_bao else ""))
        return 0
