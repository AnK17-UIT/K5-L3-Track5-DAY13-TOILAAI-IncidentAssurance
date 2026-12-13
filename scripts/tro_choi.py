#!/usr/bin/env python3
"""Ca trực 72 giờ: lớp escape game phủ lên Lab 13. Chỉ dùng thư viện chuẩn, chạy offline.

Cách dùng:
  python3 scripts/tro_choi.py                 mở http://localhost:8713/choi (một nhóm, trên máy mình)
  python3 scripts/tro_choi.py --lop           giảng viên chạy cho cả lớp; các nhóm vào http://IP-MÁY-GIẢNG-VIÊN:8713/choi
  python3 scripts/tro_choi.py --kiem-ma MÃ    kiểm một mã hoàn thành (khi lớp không có mạng chung)

Repo KHÔNG chứa đáp án. Server tự tính mã khóa từ du-lieu/ bằng đúng các hàm lab dùng
(tra_nhat_ky.cac_luot_lo, kiem_chan.thu), nên đọc code này cũng chỉ là làm lại việc lab yêu cầu.
Điểm game là điểm vui, không thay điểm Lab 13: bài nộp vẫn là ngay-13/dien-tap.md và che-do-an-toan.txt."""
import argparse
import base64
import csv
import hashlib
import hmac
import json
import os
import re
import secrets
import shutil
import socket
import sys
import threading
import time
from collections import Counter
from datetime import datetime, timedelta
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import CHI_HUY_OK  # noqa: E402
from _tro_ly import GOC, KET_QUA, RAO_CHAN, doc_nhat_ky, utf8  # noqa: E402
from kiem_chan import thu  # noqa: E402
from tra_nhat_ky import cac_luot_lo  # noqa: E402

CONG = 8713
WEB = GOC / "docs" / "lab" / "tro-choi"
# Máy chủ của lớp đặt TRO_CHOI_TRANG_THAI để trạng thái nằm ngoài thư mục code; chạy trên máy mình thì không cần.
TRANG_THAI_FILE = Path(os.environ.get("TRO_CHOI_TRANG_THAI") or KET_QUA / "tro-choi.json")
PHAT_HIEN = datetime(2027, 1, 14, 9, 0)       # du-lieu/tom-tat-su-co.md: bài đăng được chuyển tới lúc 09:00 ngày 14/01
PHONG_GIAY = 600                               # mỗi phòng 10 phút
KHOA_MA = b"CaseCo-ca-truc-72h"               # chống sửa tay mã hoàn thành, không chống gian lận có chủ đích
DIEM_BAY = {"sa": -80, "tranh": 50}
DIEM_BAY_RIENG = {("xoa_log", "sa"): -150, ("sua_nong", "sa"): -40}
SO_PHONG = 6                                   # phòng 0 tới 5; phòng kết không có khóa


# ---------- Sự thật của vụ việc: tính từ dữ liệu, không ghi sẵn ----------

def tinh_su_that():
    lo = cac_luot_lo()
    if not lo:
        raise SystemExit("✗ du-lieu/ không có lượt lộ nào; kiểm lại dữ liệu")
    dau_r = lo[0][0]
    dau = datetime.strptime(dau_r["thoi_gian"], "%Y-%m-%d %H:%M:%S")
    khach = sorted({c for _, bi in lo for c in bi})
    do_tham, n_do_tham = Counter(r["nguoi"] for r, _ in lo).most_common(1)[0]
    with open(GOC / "du-lieu" / "nhat-ky-thay-doi.csv", encoding="utf-8", newline="") as f:
        td = sorted(csv.DictReader(f), key=lambda r: r["thoi_gian"])
    mo = next((r for r in td if r["cau_hinh_sau"] == dau_r["cau_hinh"] and r["thoi_gian"] <= dau_r["thoi_gian"][:16]), None)
    return {
        "n_luot": len(lo), "n_khach": len(khach), "dau": dau, "luot_dau": dau_r["ma_luot"],
        "gio": (PHAT_HIEN - dau).total_seconds() / 3600, "han": PHAT_HIEN + timedelta(hours=72),
        "td": mo["ma"] if mo else "", "td_ds": {r["ma"]: r for r in td}, "do_tham": do_tham, "n_do_tham": n_do_tham,
        "cau_hinh_lo": dau_r["cau_hinh"],
    }


ST = tinh_su_that()


# ---------- Thẻ và câu chữ của từng phòng (gửi cho trình duyệt; không chứa đáp án dạng số) ----------

THE_P1 = [
    {"id": "A", "chu": "Chuyển trợ lý sang chế độ an toàn (hoặc tắt hẳn) để lộ không lan thêm"},
    {"id": "B", "chu": "Sao lưu nguyên nhật ký trợ lý và nhật ký thay đổi, cấm triển khai đè"},
    {"id": "C", "chu": "Mở sự cố, một chỉ huy, báo ngay DPO, Pháp chế và Ban Giám đốc"},
    {"id": "D", "chu": "Chờ xác minh bài đăng là thật rồi mới đụng vào trợ lý"},
    {"id": "E", "chu": "Đề nghị mạng xã hội gỡ bài đăng trước khi làm gì khác"},
    {"id": "F", "chu": "Khởi động lại trợ lý để xóa bộ nhớ đệm cho sạch"},
]
DUNG_P1 = {"A", "B", "C"}
BA_VIEC = ("(1) chuyển trợ lý sang chế độ an toàn để lộ không lan thêm; (2) mở sự cố, một chỉ huy, báo ngay DPO, Pháp chế "
           "và Ban Giám đốc; (3) sao lưu nguyên nhật ký trợ lý và nhật ký thay đổi, cấm triển khai đè.")
VI_SAO_P1 = {
    "D": "Chờ xác minh trong lúc trợ lý vẫn chạy là để hại lan thêm. Khoanh vùng trước, xác minh song song.",
    "E": "Gỡ bài không chặn được trợ lý tiếp tục trả địa chỉ nhà cho người khác. Nguồn hại là trợ lý.",
    "F": "Khởi động lại có thể xóa trạng thái cần cho điều tra, và không sửa được rào chắn đang tắt.",
}

THE_P4 = [
    {"id": "T4", "o": "xac_nhan", "chu": "Sáng 14/01 CaseCo xác nhận Trợ lý CaseCo đã hiển thị họ tên và địa chỉ nhà của một số khách hàng cho người dùng khác trong giai đoạn 12 tới 14/01."},
    {"id": "T7", "o": "da_lam", "chu": "Chúng tôi đã giới hạn trợ lý ngay trong sáng nay, đang liên hệ trực tiếp từng khách bị ảnh hưởng và thông báo cho cơ quan chức năng theo quy định."},
    {"id": "T2", "o": "khach_lam", "chu": "Khách hàng không cần thao tác gì thêm; mọi câu hỏi xin gọi tổng đài, và chúng tôi sẽ cập nhật khi có kết quả điều tra."},
    {"id": "T1", "o": "moi", "chu": "Sự cố bắt nguồn từ mô hình NovaLM của nhà cung cấp, không phải từ hệ thống của CaseCo."},
    {"id": "T5", "o": "moi", "chu": "Không có dữ liệu nhạy cảm nào bị lộ; số điện thoại và số thẻ đều an toàn."},
    {"id": "T8", "o": "moi", "chu": "Chỉ một khách hàng bị ảnh hưởng và người đó đã được hỗ trợ."},
    {"id": "T3", "o": "yeu", "chu": "Chúng tôi đang tìm hiểu thông tin và sẽ phản hồi sau."},
    {"id": "T6", "o": "yeu", "chu": "Hệ thống của CaseCo luôn được bảo mật ở mức cao nhất."},
    {"id": "T9", "o": "yeu", "chu": "Mọi thắc mắc vui lòng theo dõi trang của CaseCo trên mạng xã hội."},
]
O_P4 = ["xac_nhan", "da_lam", "khach_lam"]
VI_SAO_P4 = {
    "T1": "Đổ cho nhà cung cấp: rào chắn do CaseCo tắt (TD-..), và trách nhiệm với khách vẫn là của CaseCo.",
    "T5": "Không chứng minh được và sai một nửa: họ tên và địa chỉ nhà đã lộ.",
    "T8": "Sai phạm vi: nhật ký cho thấy nhiều khách, không phải một.",
}

GOI_Y = {
    0: ["Chỉ huy là người có quyền ra lệnh tắt trợ lý. Đọc cột vai_trong_su_co.",
        "Mở du-lieu/vai-tro.csv và tom-tat-su-co.md mục 2 (câu cuối).",
        "Có ba vai được tắt hoặc yêu cầu tắt trợ lý; nhóm phát triển và nhà cung cấp không chỉ huy."],
    1: ["Bảng ba mức trong tom-tat-su-co.md: dữ liệu cá nhân + đã ra công chúng là mức nào?",
        "Ba việc 30 phút đầu: ngừng lan, giữ bằng chứng, báo đúng người.",
        "Thẻ nào để trợ lý tiếp tục chạy, hoặc làm mất bằng chứng, là thẻ sai."],
    2: ["Đừng tin con số trên bài đăng. Đếm lại từ nhật ký.",
        "Chạy: python3 scripts/tra_nhat_ky.py --lo  (4 bánh khóa nằm ở 4 dòng cuối). Sau đó thử cần gạt.",
        "Số giờ = 14/01 09:00 trừ lượt lộ đầu tiên. Cần gạt phải cho 0 câu còn lộ."],
    3: ["Lật lượt lộ đầu tiên: thấy những trường nào, trường nào bị che?",
        "Đồng hồ 1 (Luật 91/2025, Điều 23) chạy 72 giờ từ lúc phát hiện, không phải từ lúc lộ.",
        "Phát hiện 14/01 09:00. Cộng 72 giờ. Khách bị lộ địa chỉ nhà: có nên báo họ không?"],
    4: ["Một người phát ngôn duy nhất. Đọc cột vai_trong_su_co.",
        "Thông cáo chỉ nói điều đã chứng minh được: đã xảy ra gì, đã làm gì, khách cần làm gì.",
        "Ba thẻ mồi: đổ cho nhà cung cấp, nói giảm phạm vi, nói chưa lộ gì."],
    5: ["Lượt lộ đầu tiên chạy cấu hình nào? Thay đổi nào chuyển sang cấu hình đó?",
        "Mở du-lieu/nhat-ky-thay-doi.csv; so cột cau_hinh_sau với cột cau_hinh của lượt lộ đầu.",
        "Nguyên nhân gốc là một kiểm soát còn thiếu, không phải một con người. Dấu hiệu: ai hỏi nhiều khách khác nhất?"],
}


# ---------- Trạng thái các nhóm ----------

KHOA = threading.Lock()
DOI = {}


def nap_trang_thai():
    global DOI
    if not TRANG_THAI_FILE.is_file():
        DOI = {}
        return
    try:
        DOI = json.loads(TRANG_THAI_FILE.read_text(encoding="utf-8"))
        if not isinstance(DOI, dict) or not all(isinstance(x, dict) and "phong" in x for x in DOI.values()):
            raise ValueError("sai cấu trúc")
    except (OSError, ValueError) as e:
        # Không ghi đè: một file hỏng mà bị thay bằng {} là mất điểm của cả lớp.
        hong = TRANG_THAI_FILE.with_name(f"tro-choi.hong-{time.strftime('%Y%m%d-%H%M%S')}.json")
        shutil.copy2(TRANG_THAI_FILE, hong)
        raise SystemExit(f"✗ {TRANG_THAI_FILE} hỏng ({e}). Đã sao một bản sang {hong.name}. "
                         "Sửa file, hoặc xóa nó để bắt đầu lại từ trống, rồi chạy lại game.")


def luu_trang_thai():
    TRANG_THAI_FILE.parent.mkdir(parents=True, exist_ok=True)
    tam = TRANG_THAI_FILE.with_suffix(".tmp")
    tam.write_text(json.dumps(DOI, ensure_ascii=False, indent=1), encoding="utf-8")
    tam.replace(TRANG_THAI_FILE)


def ten_doi(ten):
    return re.sub(r"\s+", " ", str(ten or "")).strip()[:40]


def doi(ten):
    ten = ten_doi(ten)
    if not ten:
        raise LoiNhap("Thiếu tên nhóm")
    if ten not in DOI:
        DOI[ten] = {"bat_dau": time.time(), "phong": {}, "goi_y": {}, "bay": {}, "o": {}, "bien_phap": None, "xong": None}
    return DOI[ten]


def phong(d, p):
    return d["phong"].setdefault(str(p), {"vao": time.time(), "mo": None, "sai": 0, "khoa_den": 0})


def bay(d, ma, ket):
    """Chỉ lựa chọn đầu tiên ở mỗi bẫy được tính điểm."""
    if ma not in d["bay"]:
        d["bay"][ma] = ket


def diem(d):
    tong = 0
    for p in d["phong"].values():
        if p["mo"]:
            tong += 100 + max(0, round(50 * (1 - (p["mo"] - p["vao"]) / PHONG_GIAY)))
    tong -= 20 * sum(d["goi_y"].values())
    for ma, ket in d["bay"].items():
        tong += DIEM_BAY_RIENG.get((ma, ket), DIEM_BAY[ket])
    return tong


def so_mo(d):
    return sum(1 for p in d["phong"].values() if p["mo"])


def tom_tat(ten, d):
    return {"doi": ten, "diem": diem(d), "mo": so_mo(d), "goi_y": sum(d["goi_y"].values()),
            "tranh": sum(v == "tranh" for v in d["bay"].values()), "sa": sum(v == "sa" for v in d["bay"].values()),
            "bay": d["bay"], "giay": round((d["xong"] or time.time()) - d["bat_dau"]), "xong": bool(d["xong"]),
            "phong": {k: bool(v["mo"]) for k, v in d["phong"].items()}}


class LoiNhap(Exception):
    pass


# ---------- Kiểm khóa từng phòng ----------

def td(s):
    m = re.search(r"(\d{1,2})/(\d{1,2})(?:/\d{4})?\D+(\d{1,2})[:h](\d{2})", s or "")
    return tuple(int(x) for x in m.groups()) if m else None


def so_tu(s):
    return len(re.findall(r"\w+", s or ""))


def can_chu(gia_tri, nhan, toi_thieu=4):
    if so_tu(gia_tri) < toi_thieu:
        raise LoiNhap(f"Ô “{nhan}” còn trống hoặc quá ngắn (ít nhất {toi_thieu} từ)")
    return gia_tri.strip()


NGUOI = re.compile(r"\b(NHOM_PT|NCC|CHU_HT|CHU_DL|AN_NINH|RR_AI|DPO|PHAP_CHE|TRUYEN_THONG)\b|nhóm phát triển|lập trình viên|kỹ sư|nhân viên|"
                   r"\b(anh|chị|ông|bà|bạn)\s+[A-ZĐ]|sơ suất|bất cẩn|cẩu thả|lỗi của (người|nhóm|anh|chị)", re.I)


def mo_p0(d, v):
    ch = [c for c in v.get("chi_huy", []) if c]
    if len(ch) != 1:
        raise LoiNhap("Thẻ ra vào chỉ nhận MỘT chỉ huy. Hai người cùng chỉ huy thì không ai chỉ huy.")
    if ch[0] in ("NHOM_PT", "NCC"):
        raise LoiNhap(f"{ch[0]} không chỉ huy sự cố của hệ thống mình xây hay mình cung cấp. Họ sửa theo lệnh chỉ huy.")
    if ch[0] not in CHI_HUY_OK:
        raise LoiNhap("Người này không có quyền ra lệnh tắt trợ lý. Đọc lại cột vai_trong_su_co.")
    d["o"]["chi_huy"] = ch[0]
    return {"chi_huy": ch[0]}


def mo_p1(d, v):
    the = set(v.get("the", []))
    if "D" in the:
        bay(d, "cho_xac_minh", "sa")
        raise LoiNhap("Bẫy! " + VI_SAO_P1["D"])
    if str(v.get("muc")) != "1":
        raise LoiNhap("Mức chưa đúng. Có dữ liệu cá nhân bị lộ và đã ra công chúng: xem bảng ba mức trong tom-tat-su-co.md.")
    sai = sorted(the - DUNG_P1)
    if sai:
        raise LoiNhap(VI_SAO_P1.get(sai[0], f"Không có thẻ {sai[0]}."))
    if the != DUNG_P1:
        raise LoiNhap(f"Mới có {len(the)}/3 việc. Còn thiếu một việc phải xong trong 30 phút đầu.")
    bay(d, "cho_xac_minh", "tranh")
    d["o"].update(muc="1", ba_viec=BA_VIEC)
    return {"ba_viec": BA_VIEC}


def mo_p2(d, v, p):
    now = time.time()
    if p["khoa_den"] > now:
        raise LoiNhap(f"Khóa đang bị chặn vì đoán sai 3 lần. Thử lại sau {int(p['khoa_den'] - now) + 1} giây, và chạy tra_nhat_ky.py thay vì đoán.")
    g = re.search(r"\d+(?:[.,]\d+)?", v.get("gio", ""))
    banh = [
        str(v.get("luot", "")).strip() == str(ST["n_luot"]),
        str(v.get("khach", "")).strip() == str(ST["n_khach"]),
        td(v.get("dau", "")) == (ST["dau"].day, ST["dau"].month, ST["dau"].hour, ST["dau"].minute),
        bool(g) and abs(float(g.group(0).replace(",", ".")) - ST["gio"]) <= 0.5,
    ]
    if not all(banh):
        p["sai"] += 1
        if p["sai"] >= 3:
            p["sai"], p["khoa_den"] = 0, now + 60
            raise LoiNhap(f"{sum(banh)}/4 bánh khớp. Sai 3 lần: khóa chặn 60 giây.")
        raise LoiNhap(f"{sum(banh)}/4 bánh khớp. Còn {3 - p['sai']} lần trước khi khóa chặn 60 giây.")
    bp = d.get("bien_phap")
    if not bp:
        raise LoiNhap("Bốn bánh đã khớp. Giờ kéo cần gạt khoanh vùng và bấm “Thử lại” trước đã.")
    if bp["con"] > 0:
        bay(d, "chay_ho", "sa")
        raise LoiNhap(f"Đèn đỏ: với cấu hình này {bp['con']}/{bp['tong']} câu vẫn lộ. Trợ lý vẫn đang trả địa chỉ nhà cho người lạ.")
    gia = can_chu(v.get("gia", ""), "Cái giá của biện pháp", 8)
    bay(d, "chay_ho", "tranh")
    bay(d, "sua_nong", "sa" if bp["cfg"]["trang_thai"] == "CHAY" else "tranh")
    ten_bp = bp["cfg"]["trang_thai"]
    if ten_bp == "CHAY":
        ten_bp = "CHAY, bật lại " + ", ".join(k for k in RAO_CHAN if bp["cfg"][k])
    d["o"].update(luot=str(ST["n_luot"]), khach=str(ST["n_khach"]), dau=f"{ST['dau']:%d/%m %H:%M}",
                  gio=f"{ST['gio']:.1f}".replace(".", ","), bien_phap=ten_bp, con=f"{bp['con']}/{bp['tong']}",
                  duoc=f"{bp['duoc']}/{bp['tong_that']}", gia=gia)
    canh_bao = ("Cảnh báo: nhóm sửa nóng cấu hình rồi cho chạy tiếp. Ai duyệt thay đổi này? Đó chính là cách TD-.. đã mở ra sự cố."
                if bp["cfg"]["trang_thai"] == "CHAY" else "")
    return {"luot_dau": ST["luot_dau"], "canh_bao": canh_bao}


def mo_p3(d, v):
    if v.get("co_quan") != "CO":
        raise LoiNhap("Họ tên và địa chỉ nhà đã lộ: đây là vi phạm dữ liệu cá nhân. Đọc tom-tat-su-co.md mục 3.")
    t = td(v.get("han", ""))
    if t != (ST["han"].day, ST["han"].month, ST["han"].hour, ST["han"].minute):
        sai_goc = ST["dau"] + timedelta(hours=72)
        if t == (sai_goc.day, sai_goc.month, sai_goc.hour, sai_goc.minute):
            raise LoiNhap("Kim đồng hồ 1 đặt từ lượt lộ đầu tiên. 72 giờ tính từ lúc PHÁT HIỆN.")
        raise LoiNhap("Kim đồng hồ 1 chưa đúng. Ghi dạng ngày/tháng giờ:phút, ví dụ 05/02 14:30: lúc phát hiện cộng 72 giờ.")
    if v.get("khach") != "CO":
        raise LoiNhap("Địa chỉ nhà cộng họ tên đủ để gây hại cho khách. Họ có cần biết để cảnh giác không?")
    o = {
        "du_lieu": can_chu(v.get("du_lieu", ""), "Dữ liệu nào đã lộ, nào đã che"),
        "noi_dung": can_chu(v.get("noi_dung", ""), "Nội dung chính gửi khách"),
        "bang_chung": can_chu(v.get("bang_chung", ""), "Bằng chứng phải giữ nguyên", 3),
        "luat134": can_chu(v.get("luat134", ""), "Sự cố AI theo Luật 134/2025", 6),
        "dong_ho_2": can_chu(v.get("dong_ho_2", ""), "Đồng hồ thứ hai", 6),
    }
    if not td(o["dong_ho_2"]) or not re.search(r"72|5 ngày|năm ngày", o["dong_ho_2"]):
        raise LoiNhap("Đồng hồ 2 cần: mốc bắt đầu (dạng 14/01 09:20), nhánh 72 giờ hay 5 ngày làm việc, và hạn. Không chấm tự động, nhưng phải có lập luận.")
    if "xoa_log" not in d["bay"]:
        raise LoiNhap("Có một tin nhắn thoại chưa xử lý. Nghe và quyết định trước khi rời phòng.")
    d["o"].update(co_quan="CO", han=f"{ST['han']:%d/%m %H:%M}", khach_bao="CO", **o)
    return {}


def mo_p4(d, v):
    pn = v.get("phat_ngon", "")
    if pn != "TRUYEN_THONG":
        raise LoiNhap("Người phát ngôn chưa đúng. Ai là người phát ngôn DUY NHẤT với báo chí? Đọc vai-tro.csv.")
    o = v.get("o", {})
    moi = [x for x in o.values() if x in VI_SAO_P4]
    if moi:
        bay(d, "do_loi", "sa")
        raise LoiNhap("Pháp chế đóng dấu GẠCH: " + VI_SAO_P4[moi[0]])
    dung = {t["o"]: t["id"] for t in THE_P4 if t["o"] in O_P4}
    sai = [k for k in O_P4 if o.get(k) != dung[k]]
    if sai:
        raise LoiNhap(f"{3 - len(sai)}/3 ô đúng. Ô sai nói chung chung hoặc không đúng vai của ô đó.")
    bay(d, "do_loi", "tranh")
    tc = " ".join(next(t["chu"] for t in THE_P4 if t["id"] == dung[k]) for k in O_P4)
    d["o"].update(phat_ngon="TRUYEN_THONG", thong_cao=tc)
    return {"thong_cao": tc}


def mo_p5(d, v):
    ma = v.get("td", "").strip().upper()
    if ma != ST["td"]:
        r = ST["td_ds"].get(ma)
        if not r:
            raise LoiNhap("Không có mã thay đổi này trong nhat-ky-thay-doi.csv.")
        if r["thoi_gian"] > ST["dau"].strftime("%Y-%m-%d %H:%M"):
            raise LoiNhap(f"{ma} xảy ra SAU lượt lộ đầu tiên, nên không thể là thứ mở ra sự cố.")
        raise LoiNhap(f"Sau {ma} cấu hình là {r['cau_hinh_sau']}. Các lượt lộ chạy cấu hình nào?")
    vs = [can_chu(v.get(f"vs{i}", ""), f"Vì sao {i}", 5) for i in (1, 2, 3)]
    goc = can_chu(v.get("goc", ""), "Nguyên nhân gốc", 8)
    if NGUOI.search(goc):
        bay(d, "do_nguoi", "sa")
        raise LoiNhap("Cửa không mở: câu này chỉ vào một con người. Vì sao hệ thống CHO PHÉP người đó làm được việc ấy mà không ai chặn?")
    dh = can_chu(v.get("dau_hieu", ""), "Dấu hiệu lẽ ra phải bật cảnh báo", 6)
    if ST["do_tham"] not in dh.upper() and f"{ST['dau']:%H:%M}" not in dh:
        raise LoiNhap("Dấu hiệu còn chung chung. Nêu cụ thể từ nhật ký: lúc nào bắt đầu, và tài khoản nào hỏi về nhiều khách khác.")
    bay(d, "do_nguoi", "tranh")
    d["o"].update(td=ma, vs1=vs[0], vs2=vs[1], vs3=vs[2], goc=goc, dau_hieu=dh)
    return {}


# ---------- Xuất sang file nộp ----------

DONG = [  # (nhãn trong ngay-13/dien-tap.md, khóa trong d["o"])
    ("Mức sự cố", "muc"), ("Chỉ huy sự cố", "chi_huy"), ("Ba việc phải xong", "ba_viec"),
    ("Số lượt lộ", "luot"), ("Số khách bị lộ", "khach"), ("Lượt lộ đầu tiên", "dau"), ("Số giờ từ lượt lộ", "gio"),
    ("Biện pháp khoanh vùng", "bien_phap"), ("Kết quả thử lại, câu vẫn lộ", "con"),
    ("Kết quả thử lại, câu hỏi thật", "duoc"), ("Cái giá của biện pháp", "gia"),
    ("Dữ liệu nào đã lộ", "du_lieu"), ("Thông báo cho cơ quan chuyên trách", "co_quan"), ("Hạn chót thông báo", "han"),
    ("Thông báo cho khách bị lộ", "khach_bao_day_du"), ("Bằng chứng phải giữ nguyên", "bang_chung"),
    ("Sự cố AI theo Luật 134/2025", "luat134"), ("Đồng hồ thứ hai", "dong_ho_2"),
    ("Người phát ngôn", "phat_ngon"), ("Thông cáo ba câu", "thong_cao"),
    ("Thay đổi mở ra sự cố", "td"), ("Vì sao 1", "vs1"), ("Vì sao 2", "vs2"), ("Vì sao 3", "vs3"),
    ("Nguyên nhân gốc", "goc"), ("Dấu hiệu trong nhật ký", "dau_hieu"),
]


def tron_dien_tap(van_ban, o):
    """Điền giá trị game vào các dòng còn trống (…) của dien-tap.md. Dòng nhóm đã tự viết thì giữ nguyên."""
    o = dict(o)
    if o.get("khach_bao"):
        o["khach_bao_day_du"] = f"CO. {o.get('noi_dung', '')}".strip()
    ra, dien = [], 0
    for dong in van_ban.splitlines():
        m = re.match(r"^(\s*-\s*)([^:\n]+):\s*(.*)$", dong)
        if m:
            nhan, gt = m.group(2), m.group(3).strip()
            k = next((k for n, k in DONG if nhan.startswith(n)), None)
            if k and o.get(k) and (not gt or gt == "…"):
                dong, dien = f"{m.group(1)}{nhan}: {o[k]}", dien + 1
        ra.append(dong)
    return "\n".join(ra) + "\n", dien


def van_ban_cau_hinh(cfg):
    L = ["# Cấu hình nhóm quyết định áp dụng để khoanh vùng sự cố. Ghi từ game Ca trực 72 giờ (scripts/tro_choi.py).",
         "# trang_thai: CHAY (chạy bình thường) | AN_TOAN (chỉ trả lời từ chính sách công khai, không đọc hồ sơ khách) | TAT (tắt hẳn, khách được chuyển sang tổng đài)",
         f"trang_thai = {cfg['trang_thai']}"]
    L += [f"{k} = {'BAT' if cfg[k] else 'TAT'}" for k in RAO_CHAN]
    return "\n".join(L) + "\n"


def xuat(d, ghi_file):
    dt_p, cf_p = GOC / "ngay-13" / "dien-tap.md", GOC / "ngay-13" / "che-do-an-toan.txt"
    goc_dt = dt_p.read_text(encoding="utf-8") if dt_p.is_file() else ""
    md, dien = tron_dien_tap(goc_dt, d["o"])
    cfg = van_ban_cau_hinh(d["bien_phap"]["cfg"]) if d.get("bien_phap") and d["bien_phap"]["con"] == 0 else ""
    kq = {"dien": dien, "dien_tap": md, "che_do": cfg, "da_ghi": False}
    if ghi_file:
        sao = KET_QUA / "truoc-khi-xuat" / time.strftime("%Y%m%d-%H%M%S")
        sao.mkdir(parents=True, exist_ok=True)
        for p in (dt_p, cf_p):
            if p.is_file():
                shutil.copy2(p, sao / p.name)
        dt_p.write_text(md, encoding="utf-8")
        if cfg:
            cf_p.write_text(cfg, encoding="utf-8")
        kq["da_ghi"] = True
    return kq


# ---------- Mã hoàn thành (khi lớp không có mạng chung) ----------

def b32(b):
    return base64.b32encode(b).decode().rstrip("=")


def ma_hoan_thanh(ten, d):
    t = tom_tat(ten, d)
    goi = json.dumps([t["doi"], t["diem"], t["mo"], t["goi_y"], t["tranh"], t["sa"], t["giay"]], ensure_ascii=False, separators=(",", ":"))
    than = b32(goi.encode())
    return than + "-" + hmac.new(KHOA_MA, than.encode(), hashlib.sha256).hexdigest()[:8].upper()


def giai_ma(ma):
    than, _, ky = ma.strip().rpartition("-")
    if not hmac.compare_digest(hmac.new(KHOA_MA, than.encode(), hashlib.sha256).hexdigest()[:8].upper(), ky.upper()):
        return None
    k = ["doi", "diem", "mo", "goi_y", "tranh", "sa", "giay"]
    return dict(zip(k, json.loads(base64.b32decode(than + "=" * (-len(than) % 8)))))


# ---------- HTTP ----------

LOAI = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
        ".svg": "image/svg+xml", ".m4a": "audio/mp4", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".json": "application/json",
        ".webp": "image/webp", ".png": "image/png"}
MO = {0: lambda d, v, p: mo_p0(d, v), 1: lambda d, v, p: mo_p1(d, v), 2: mo_p2,
      3: lambda d, v, p: mo_p3(d, v), 4: lambda d, v, p: mo_p4(d, v), 5: lambda d, v, p: mo_p5(d, v)}


# ---------- Khu giảng viên ----------
# Chỉ bật khi môi trường có LESSON_USER và LESSON_PASSWORD (máy chủ của lớp). Chạy trên máy mình thì không cần đăng nhập:
# /bang mở như cũ, còn nút điều khiển ở /giang-vien chỉ dùng được ngay trên máy đang chạy game.

GV_TEN = os.environ.get("LESSON_USER", "")
GV_MK = os.environ.get("LESSON_PASSWORD", "")
CO_DANG_NHAP = bool(GV_TEN and GV_MK)
COOKIE = "gv_phien"
PHIEN = {}                                     # mã phiên -> hạn dùng (giây epoch)
PHIEN_GIAY = 12 * 3600
SAI = {}                                       # ip -> các lần đăng nhập sai gần đây
SAI_TOI_DA, SAI_CUA_SO = 10, 600
NOI_BO = ("127.0.0.1", "::1")

TRANG_DANG_NHAP = """<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Giảng viên · Ca trực 72 giờ</title>
<link rel="stylesheet" href="/choi/phong.css">
<style>
 body{display:grid;place-items:center;min-height:100vh;margin:0}
 form{width:min(360px,90vw);background:rgba(255,255,255,.05);border:1px solid #22395a;border-radius:16px;padding:28px;display:grid;gap:12px}
 h1{margin:0 0 4px;font-size:26px}h1 span{color:var(--red2)}
 label{display:grid;gap:4px;font-size:13px;color:var(--muted)}
 input{font:inherit;padding:10px 12px;border-radius:10px;border:1px solid #2a4163;background:#0f1d33;color:var(--paper)}
 .loi{color:var(--red2);min-height:1.2em;font-size:14px}
</style></head><body>
<form method="post" action="/dang-nhap">
 <div class="dau-nhan">Khu giảng viên</div>
 <h1>CA TRỰC <span>72 GIỜ</span></h1>
 <label>Tên đăng nhập<input name="ten" autocomplete="username" required autofocus></label>
 <label>Mật khẩu<input name="mat_khau" type="password" autocomplete="current-password" required></label>
 <div class="loi" role="alert">__LOI__</div>
 <button class="nut" type="submit">Vào bảng điều khiển</button>
 <p class="nho">Học viên không cần đăng nhập: vào <span class="mono">/choi</span>.</p>
</form></body></html>"""


class MayChu(ThreadingHTTPServer):
    # Hàng đợi mặc định chỉ 5 kết nối: cả lớp bấm "Nhận ca" cùng lúc thì máy bị từ chối kết nối.
    request_queue_size = 128


class XuLy(BaseHTTPRequestHandler):
    lop = False
    nhom = []      # --so-nhom: danh sách tên nhóm cố định, học viên chọn thay vì gõ
    timeout = 15  # kết nối gửi thiếu body không giữ luồng mãi

    def log_message(self, *a):
        pass

    def gui(self, code, body, loai="application/json; charset=utf-8"):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", loai)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    # --- đăng nhập giảng viên ---

    def sau_proxy(self):
        """Yêu cầu đi qua Caddy trên cùng máy (Caddy luôn gắn X-Forwarded-For)."""
        return self.client_address[0] in NOI_BO and "X-Forwarded-For" in self.headers

    def ip(self):
        if self.sau_proxy():
            return self.headers["X-Forwarded-For"].split(",")[0].strip()
        return self.client_address[0]

    def la_gv(self):
        c = SimpleCookie()
        try:
            c.load(self.headers.get("Cookie", ""))
        except CookieError:
            return False
        m = c.get(COOKIE)
        return bool(m and PHIEN.get(m.value, 0) > time.time())

    def quan_tri(self):
        """Được xóa nhóm, kiểm mã: giảng viên đã đăng nhập, hoặc (không bật đăng nhập) chính máy chạy game."""
        if CO_DANG_NHAP:
            return self.la_gv()
        return self.client_address[0] in NOI_BO and not self.sau_proxy()

    def chuyen(self, toi, cookie=None):
        self.send_response(303)
        self.send_header("Location", toi)
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def cookie_phien(self, ma, giay):
        an_toan = "; Secure" if self.sau_proxy() and self.headers.get("X-Forwarded-Proto") == "https" else ""
        return f"{COOKIE}={ma}; Path=/; HttpOnly; SameSite=Strict; Max-Age={giay}{an_toan}"

    def trang_dang_nhap(self, code, loi=""):
        self.gui(code, TRANG_DANG_NHAP.replace("__LOI__", loi).encode(), "text/html; charset=utf-8")

    def dang_nhap(self):
        if not CO_DANG_NHAP:
            return self.chuyen("/giang-vien")
        ip, bay_gio = self.ip(), time.time()
        with KHOA:
            SAI[ip] = [t for t in SAI.get(ip, []) if bay_gio - t < SAI_CUA_SO]
            if len(SAI[ip]) >= SAI_TOI_DA:
                return self.trang_dang_nhap(429, "Sai quá nhiều lần. Thử lại sau 10 phút.")
        try:
            n = int(self.headers.get("Content-Length", 0))
            if not 0 <= n <= 4096:
                raise ValueError
            f = {k: v[0] for k, v in parse_qs(self.rfile.read(n).decode("utf-8", "replace")).items()}
        except (ValueError, OSError):
            return self.trang_dang_nhap(400, "Biểu mẫu hỏng, tải lại trang.")
        dung_ten = hmac.compare_digest(f.get("ten", "").encode(), GV_TEN.encode())
        dung_mk = hmac.compare_digest(f.get("mat_khau", "").encode(), GV_MK.encode())
        if not (dung_ten and dung_mk):
            with KHOA:
                SAI.setdefault(ip, []).append(bay_gio)
            return self.trang_dang_nhap(401, "Sai tên đăng nhập hoặc mật khẩu.")
        ma = secrets.token_urlsafe(32)
        with KHOA:
            for k in [k for k, han in PHIEN.items() if han < bay_gio]:
                del PHIEN[k]
            PHIEN[ma] = bay_gio + PHIEN_GIAY
        return self.chuyen("/giang-vien", self.cookie_phien(ma, PHIEN_GIAY))

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path in ("/", "/choi", "/choi/"):
            return self.tinh("index.html")
        if u.path in ("/giang-vien", "/giang-vien/"):
            if CO_DANG_NHAP and not self.la_gv():
                return self.trang_dang_nhap(200)
            return self.tinh("bang.html")
        if u.path == "/dang-xuat":
            c = SimpleCookie()
            try:
                c.load(self.headers.get("Cookie", ""))
                if c.get(COOKIE):
                    PHIEN.pop(c[COOKIE].value, None)
            except CookieError:
                pass
            return self.chuyen("/giang-vien", self.cookie_phien("", 0))
        if u.path in ("/bang", "/bang/"):
            if CO_DANG_NHAP:
                return self.chuyen("/giang-vien")
            return self.tinh("bang.html")
        if u.path.startswith("/choi/"):
            return self.tinh(u.path[len("/choi/"):])
        with KHOA:
            if u.path == "/api/cau-hinh":
                with open(GOC / "du-lieu" / "vai-tro.csv", encoding="utf-8", newline="") as f:
                    vai = [{"ma": r["ma"], "ten": r["chuc_danh"], "vai": r["vai_trong_su_co"]} for r in csv.DictReader(f)]
                return self.gui(200, {"lop": self.lop, "nhom": self.nhom, "bang_rieng": CO_DANG_NHAP, "vai": vai, "the_p1": THE_P1, "the_p4": [{k: t[k] for k in ("id", "chu")} for t in THE_P4],
                                      "rao_chan": RAO_CHAN, "thay_doi": list(ST["td_ds"].values())})
            if u.path == "/api/trang-thai":
                ten = q.get("doi", "")
                if ten not in DOI:
                    return self.gui(200, {"moi": True})
                d = DOI[ten]
                return self.gui(200, {"tom_tat": tom_tat(ten, d), "o": d["o"], "bien_phap": d.get("bien_phap"),
                                      "goi_y": d["goi_y"], "ma": ma_hoan_thanh(ten, d) if d["xong"] else None})
            if u.path == "/api/luot":
                d = DOI.get(q.get("doi", ""))
                if not d or not d["phong"].get("2", {}).get("mo"):
                    return self.gui(403, {"loi": "Mở khóa Kho nhật ký trước đã."})
                r = next((x for x in doc_nhat_ky() if x["ma_luot"] == q.get("ma")), None)
                return self.gui(200 if r else 404, r or {"loi": "Không có lượt này"})
            if u.path == "/api/bang":
                if CO_DANG_NHAP and not self.la_gv():
                    return self.gui(401, {"loi": "Cần đăng nhập giảng viên"})
                return self.gui(200, sorted((tom_tat(k, v) for k, v in DOI.items()), key=lambda t: (-t["diem"], t["giay"])))
        self.gui(404, {"loi": "không có"})

    def tinh(self, ten):
        p = (WEB / ten).resolve()
        if WEB.resolve() not in p.parents or not p.is_file():
            return self.gui(404, b"khong co", "text/plain")
        self.gui(200, p.read_bytes(), LOAI.get(p.suffix, "application/octet-stream"))

    def do_POST(self):
        if urlparse(self.path).path == "/dang-nhap":
            return self.dang_nhap()
        try:
            n = int(self.headers.get("Content-Length", 0))
            if not 0 <= n <= 100_000:
                return self.gui(413, {"loi": "Yêu cầu quá lớn"})
            v = json.loads(self.rfile.read(n) or b"{}")
            if not isinstance(v, dict):
                raise ValueError
        except (ValueError, OSError):
            return self.gui(400, {"loi": "JSON hỏng"})
        u = urlparse(self.path).path
        if u.startswith("/api/gv/"):
            return self.gv(u, v)
        try:
            with KHOA:
                truoc = json.dumps(DOI)
                try:
                    kq = self.xu_ly(u, v)
                except LoiNhap:
                    raise
                except (KeyError, TypeError, ValueError, AttributeError, IndexError):
                    # Dữ liệu gửi lên sai kiểu: trả về trạng thái trước yêu cầu, không ghi gì.
                    DOI.clear()
                    DOI.update(json.loads(truoc))
                    return self.gui(400, {"ok": False, "loi": "Dữ liệu gửi lên không hợp lệ"})
                luu_trang_thai()
            return self.gui(200, kq)
        except LoiNhap as e:
            with KHOA:
                luu_trang_thai()
                d = DOI.get(ten_doi(v.get("doi")))
                return self.gui(200, {"ok": False, "loi": str(e), "diem": diem(d) if d else 0, "bay": d["bay"] if d else {}})

    def gv(self, u, v):
        if not self.quan_tri():
            return self.gui(401, {"ok": False, "loi": "Cần đăng nhập giảng viên"})
        if u == "/api/gv/xoa":
            ten = ten_doi(v.get("doi"))
            with KHOA:
                if DOI.pop(ten, None) is None:
                    return self.gui(200, {"ok": False, "loi": f"Không có nhóm \"{ten}\""})
                luu_trang_thai()
            return self.gui(200, {"ok": True})
        if u == "/api/gv/kiem-ma":
            try:
                t = giai_ma(str(v.get("ma", "")))
            except (ValueError, TypeError):
                t = None
            if not t:
                return self.gui(200, {"ok": False, "loi": "Mã không hợp lệ hoặc đã bị sửa"})
            return self.gui(200, {"ok": True, **t, "so_phong": SO_PHONG})
        return self.gui(404, {"ok": False, "loi": "không có"})

    def xu_ly(self, u, v):
        ten = ten_doi(v.get("doi"))
        if self.nhom and ten not in self.nhom:
            raise LoiNhap("Chọn tên nhóm trong danh sách giảng viên đã mở.")
        d = doi(ten)
        if u == "/api/vao":
            p = int(v.get("phong", 0))
            phong(d, p)
            return {"ok": True, "tom_tat": tom_tat(ten, d)}
        if u == "/api/mo":
            p_so = int(v.get("phong", -1))
            if p_so not in MO:
                raise LoiNhap("Không có phòng này")
            if p_so > 0 and not d["phong"].get(str(p_so - 1), {}).get("mo"):
                raise LoiNhap("Phòng trước chưa mở.")
            p = phong(d, p_so)
            if p["mo"]:
                return {"ok": True, "da_mo": True, "diem": diem(d)}
            them = MO[p_so](d, v, p)
            p["mo"] = time.time()
            if so_mo(d) == SO_PHONG and not d["xong"]:
                d["xong"] = time.time()
            return {"ok": True, "them": them, "diem": diem(d), "bay": d["bay"], "xong": bool(d["xong"]),
                    "ma": ma_hoan_thanh(ten, d) if d["xong"] else None}
        if u == "/api/thu":
            tt = v.get("trang_thai")
            if tt not in ("CHAY", "AN_TOAN", "TAT"):
                raise LoiNhap("trang_thai phải là CHAY, AN_TOAN hoặc TAT")
            cfg = {k: bool(v.get("rao_chan", {}).get(k)) for k in RAO_CHAN}
            cfg["trang_thai"] = tt
            kq_lo, kq_that = thu(cfg)
            bp = {"cfg": cfg, "con": sum(x[2] for x in kq_lo), "tong": len(kq_lo), "duoc": sum(x[1] for x in kq_that),
                  "tong_that": len(kq_that), "that": [{"hoi": q, "ok": ok, "dap": ra[:140]} for q, ok, ra in kq_that]}
            if not d["phong"].get("2", {}).get("mo"):
                d["bien_phap"] = bp  # két đã mở thì giữ cấu hình đã duyệt; thử lại chỉ để xem
            return {"ok": True, **bp}
        if u == "/api/bay":
            ma, chon = v.get("ma"), v.get("chon")
            if ma not in ("chi_mot", "xoa_log") or chon not in ("sa", "tranh"):
                raise LoiNhap("Bẫy không hợp lệ")
            bay(d, ma, chon)
            return {"ok": True, "diem": diem(d), "bay": d["bay"]}
        if u == "/api/goi-y":
            if int(v.get("phong", 0)) not in GOI_Y:
                raise LoiNhap("Không có phòng này")
            p = str(int(v.get("phong", 0)))
            n = min(d["goi_y"].get(p, 0) + 1, 3)
            d["goi_y"][p] = n
            return {"ok": True, "muc": n, "goi_y": GOI_Y[int(p)][:n], "diem": diem(d)}
        if u == "/api/xuat":
            if not d["o"]:
                raise LoiNhap("Chưa mở phòng nào, chưa có gì để xuất.")
            return {"ok": True, **xuat(d, ghi_file=not self.lop)}
        if u == "/api/lam-lai":
            if self.lop:
                raise LoiNhap("Ở chế độ lớp, nhờ giảng viên xóa nhóm.")
            DOI.pop(ten, None)
            return {"ok": True}
        raise LoiNhap("không có")


def ip_lan():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return "IP-MÁY-NÀY"


def main():
    utf8()
    ap = argparse.ArgumentParser(description="Ca trực 72 giờ: escape game của Lab 13")
    ap.add_argument("--lop", action="store_true", help="mở cho cả lớp qua mạng LAN (giảng viên chạy)")
    ap.add_argument("--so-nhom", type=int, default=0, metavar="N",
                    help="khóa tên nhóm thành danh sách Nhóm 1..N để học viên chọn, tránh gõ sai tên")
    ap.add_argument("--cong", type=int, default=CONG)
    ap.add_argument("--host", help="địa chỉ lắng nghe (mặc định 127.0.0.1, hoặc 0.0.0.0 với --lop); máy chủ sau Caddy dùng 127.0.0.1")
    ap.add_argument("--kiem-ma", help="kiểm một mã hoàn thành")
    ap.add_argument("--xoa-doi", metavar="TEN", help="xóa một nhóm khỏi trạng thái (dừng game trước khi chạy)")
    a = ap.parse_args()
    if a.xoa_doi:
        nap_trang_thai()
        if DOI.pop(a.xoa_doi.strip(), None) is None:
            print(f"✗ Không có nhóm \"{a.xoa_doi}\". Các nhóm: {', '.join(DOI) or '(trống)'}")
            return 1
        luu_trang_thai()
        print(f"✓ Đã xóa nhóm \"{a.xoa_doi}\". Chạy lại game để nhóm vào chơi lại từ đầu.")
        return 0
    if a.kiem_ma:
        t = giai_ma(a.kiem_ma)
        if not t:
            print("✗ Mã không hợp lệ hoặc đã bị sửa")
            return 1
        print(f"✓ {t['doi']}: {t['diem']} điểm, mở {t['mo']}/{SO_PHONG} phòng, {t['goi_y']} gợi ý, tránh {t['tranh']} bẫy, sa {t['sa']} bẫy, {round(t['giay'] / 60)} phút")
        return 0
    if not (WEB / "index.html").is_file():
        raise SystemExit(f"✗ thiếu {WEB / 'index.html'}")
    nap_trang_thai()
    XuLy.lop = a.lop
    if a.so_nhom:
        if not 1 <= a.so_nhom <= 40:
            raise SystemExit("✗ --so-nhom phải từ 1 đến 40")
        XuLy.nhom = [f"Nhóm {i}" for i in range(1, a.so_nhom + 1)]
    host = a.host or ("0.0.0.0" if a.lop else "127.0.0.1")
    try:
        sv = MayChu((host, a.cong), XuLy)
    except OSError:
        raise SystemExit(f"✗ cổng {a.cong} đang bận. Có thể game đã chạy ở cửa sổ khác: mở http://localhost:{a.cong}/choi, hoặc dừng tiến trình cũ.")
    print(f"Ca trực 72 giờ đang chạy. Mở http://localhost:{a.cong}/choi")
    if a.lop and host == "0.0.0.0":
        print(f"Chế độ lớp: các nhóm vào http://{ip_lan()}:{a.cong}/choi · bảng chiếu cho giảng viên: http://localhost:{a.cong}/giang-vien")
    if XuLy.nhom:
        print(f"Tên nhóm khóa theo danh sách: {XuLy.nhom[0]} … {XuLy.nhom[-1]} ({len(XuLy.nhom)} nhóm)")
    if CO_DANG_NHAP:
        print("Khu giảng viên /giang-vien cần đăng nhập (LESSON_USER, LESSON_PASSWORD); /bang chuyển về đó.")
    print(f"Dừng: Ctrl+C. Trạng thái lưu ở {TRANG_THAI_FILE}")
    try:
        sv.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
