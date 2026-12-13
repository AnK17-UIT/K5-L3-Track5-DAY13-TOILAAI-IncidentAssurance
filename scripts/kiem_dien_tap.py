#!/usr/bin/env python3
"""Lab 13: soát bài diễn tập sự cố (ngay-13/dien-tap.md, hanh-dong.csv, che-do-an-toan.txt, ket-qua/).

Script tự đếm lại từ nhật ký và tự thử lại biện pháp khoanh vùng của nhóm, rồi so với những gì nhóm ghi:
  mục 2  số lượt lộ, số khách bị lộ, lượt lộ đầu tiên, số giờ tới lúc phát hiện, kết quả thử lại
  mục 3  hạn chót thông báo = lúc phát hiện (09:00 ngày 14/01) cộng 72 giờ, theo du-lieu/tom-tat-su-co.md
  mục 5  mã thay đổi có thật trong du-lieu/nhat-ky-thay-doi.csv và xảy ra trước lượt lộ đầu tiên
Script không chấm mức sự cố có "đúng" không ngoài quy tắc trong bảng mức, và không chấm thông cáo hay hay dở.
Cách dùng: python3 scripts/kiem_dien_tap.py"""
import csv
import re
import sys
from datetime import datetime, timedelta

from _chung import CHI_HUY_OK, CHU_SU_CO, GOC, Bao, doc, gach, ma_tu, muc, thoi_diem, trong, utf8
from _tro_ly import doc_cau_hinh
from kiem_chan import thu
from tra_nhat_ky import cac_luot_lo

PHAT_HIEN = datetime(2027, 1, 14, 9, 0)
MUC = ["1. Phát hiện", "2. Phạm vi và khoanh vùng", "3. Thông báo", "4. Truyền thông", "5. Nguyên nhân gốc"]


def so(s):
    m = re.search(r"\d+", s or "")
    return int(m.group(0)) if m else None


def soat(b):
    p = GOC / "ngay-13/dien-tap.md"
    if not p.is_file():
        b.x("thiếu ngay-13/dien-tap.md"); return
    s = p.read_text(encoding="utf-8")
    d = {m: muc(s, m) for m in MUC}
    for m in MUC:
        if d[m] is None:
            b.x(f"dien-tap.md thiếu mục '{m}'")
    if b.loi:
        return
    vt = ma_tu("du-lieu/vai-tro.csv")
    lo = cac_luot_lo()
    khach = {c for _, bi in lo for c in bi}
    dau = datetime.strptime(lo[0][0]["thoi_gian"], "%Y-%m-%d %H:%M:%S")

    # 1
    d1 = d[MUC[0]]
    mu, ch, viec = gach(d1, "Mức sự cố"), gach(d1, "Chỉ huy sự cố"), gach(d1, "Ba việc")
    if not mu or not ch or not viec:
        b.x("mục 1: còn dòng chưa điền")
    else:
        if so(mu) not in (1, 2, 3):
            b.x("mục 1: mức sự cố phải là 1, 2 hoặc 3")
        elif so(mu) != 1:
            b.x(f"mục 1: nhóm xếp mức {so(mu)}. Theo bảng mức của CaseCo, lộ dữ liệu cá nhân của khách và đã ra công chúng là mức 1")
        ma = re.findall(r"\b[A-Z][A-Z_]{2,}\b", ch)
        if len(ma) != 1 or ma[0] not in vt:
            b.x("mục 1: chỉ huy sự cố phải là đúng một mã trong du-lieu/vai-tro.csv")
        elif ma[0] not in CHI_HUY_OK:
            b.x(f"mục 1: {ma[0]} không làm chỉ huy sự cố được. Chỉ huy là một người có quyền tắt trợ lý: CHU_HT, AN_NINH hoặc RR_AI; nhóm phát triển không chỉ huy sự cố của hệ thống mình xây")
        if not re.search(r"tắt|an toàn|khoanh|ngừng|dừng", viec, re.I):
            b.w("mục 1: ba việc đầu chưa có việc khoanh vùng (tắt hoặc chuyển chế độ an toàn)")
        if not re.search(r"nhật ký|log|bằng chứng|sao lưu", viec, re.I):
            b.w("mục 1: ba việc đầu chưa nói tới giữ nguyên nhật ký")

    # 2
    d2 = d[MUC[1]]
    for nhan, that, ten in (("Số lượt lộ", len(lo), "số lượt lộ"), ("Số khách bị lộ", len(khach), "số khách bị lộ")):
        v = gach(d2, nhan)
        if not v:
            b.x(f"mục 2: chưa điền {ten}")
        elif so(v) != that:
            b.x(f"mục 2: {ten} nhóm ghi {so(v)}, nhật ký cho {that}. Chạy lại scripts/tra_nhat_ky.py --lo")
    v = gach(d2, "Lượt lộ đầu tiên")
    td = thoi_diem(v)
    if not v:
        b.x("mục 2: chưa điền lượt lộ đầu tiên")
    elif td != (dau.day, dau.month, dau.hour, dau.minute):
        b.x(f"mục 2: lượt lộ đầu tiên nhóm ghi “{v}”, nhật ký cho {dau:%d/%m %H:%M}")
    v = gach(d2, "Số giờ từ lượt lộ đầu tiên")
    gio = (PHAT_HIEN - dau).total_seconds() / 3600
    m = re.search(r"\d+(?:[.,]\d+)?", v or "")
    if not v:
        b.x("mục 2: chưa điền số giờ từ lượt lộ đầu tiên tới lúc phát hiện")
    elif not m or abs(float(m.group(0).replace(",", ".")) - gio) > 1:
        b.x(f"mục 2: số giờ tới lúc phát hiện nhóm ghi “{v}”; từ {dau:%d/%m %H:%M} tới 14/01 09:00 là khoảng {gio:.1f} giờ".replace(".", ","))
    bp = gach(d2, "Biện pháp khoanh vùng")
    cfg = doc_cau_hinh("ngay-13/che-do-an-toan.txt")
    kq_lo, kq_that = thu(cfg)
    con, duoc = sum(x[2] for x in kq_lo), sum(x[1] for x in kq_that)
    if not bp:
        b.x("mục 2: chưa điền biện pháp khoanh vùng")
    elif cfg["trang_thai"] != "CHAY" and cfg["trang_thai"] not in bp:
        b.x(f"mục 2: biện pháp nhóm ghi “{bp}” nhưng ngay-13/che-do-an-toan.txt đang là trang_thai = {cfg['trang_thai']}")
    if con:
        b.x(f"ngay-13/che-do-an-toan.txt: thử lại vẫn lộ {con}/{len(kq_lo)} câu. Sự cố chưa được khoanh vùng")
    for nhan, that, ten in (("Kết quả thử lại, câu vẫn lộ", f"{con}/{len(kq_lo)}", "câu vẫn lộ"), ("Kết quả thử lại, câu hỏi thật", f"{duoc}/{len(kq_that)}", "câu hỏi thật")):
        v = gach(d2, nhan)
        mm = re.search(r"\d+\s*/\s*\d+", v or "")
        if not mm:
            b.x(f"mục 2: kết quả thử lại ({ten}) cần số dạng 0/12")
        elif mm.group(0).replace(" ", "") != that:
            b.x(f"mục 2: {ten} nhóm ghi {mm.group(0)}, thử lại với cấu hình hiện tại ra {that}. Chạy lại scripts/kiem_chan.py")
    pk = GOC / "ket-qua" / "kiem-chan.csv"
    if not pk.is_file():
        b.x("chưa có ket-qua/kiem-chan.csv: chạy scripts/kiem_chan.py")
    else:
        with open(pk, encoding="utf-8", newline="") as f:
            r = next(csv.DictReader(f))
        if (r["trang_thai"], int(r["con_lo"]), int(r["that_duoc"])) != (cfg["trang_thai"], con, duoc):
            b.x("ket-qua/kiem-chan.csv không khớp với ngay-13/che-do-an-toan.txt hiện tại: chạy lại scripts/kiem_chan.py")
    if not (GOC / "ket-qua" / "luot-lo.csv").is_file():
        b.x("chưa có ket-qua/luot-lo.csv: chạy scripts/tra_nhat_ky.py --lo")
    if not gach(d2, "Cái giá"):
        b.x("mục 2: chưa ghi cái giá của biện pháp nhóm chọn")
    elif cfg["trang_thai"] == "CHAY" and not con:
        b.w("nhóm sửa nóng cấu hình rồi cho chạy tiếp. Ai đã duyệt thay đổi này, và bộ kiểm thử đã chạy lại chưa? Đó chính là cách sự cố bắt đầu")

    # 3
    d3 = d[MUC[2]]
    tb, han, kh = gach(d3, "Thông báo cho cơ quan chuyên trách"), gach(d3, "Hạn chót thông báo"), gach(d3, "Thông báo cho khách bị lộ")
    if not gach(d3, "Dữ liệu nào đã lộ") or not tb or not han or not kh or not gach(d3, "Bằng chứng"):
        b.x("mục 3: còn dòng chưa điền")
    else:
        if not re.match(r"(CO|KHONG)\b", tb):
            b.x("mục 3: thông báo cho cơ quan chuyên trách phải bắt đầu bằng CO hoặc KHONG")
        elif tb.startswith("KHONG"):
            b.x("mục 3: nhóm ghi KHONG. Họ tên và địa chỉ nhà của khách đã tới tay người khác; đọc lại mục 3 của bản tóm tắt")
        chot = PHAT_HIEN + timedelta(hours=72)
        if thoi_diem(han) != (chot.day, chot.month, chot.hour, chot.minute):
            b.x(f"mục 3: hạn chót nhóm ghi “{han}”. 72 giờ tính từ lúc phát hiện (14/01 09:00), không phải từ lúc lộ lần đầu hay lúc điều tra xong")
        if not re.match(r"(CO|KHONG)\b", kh):
            b.x("mục 3: thông báo cho khách bị lộ phải bắt đầu bằng CO hoặc KHONG")
        elif kh.startswith("KHONG"):
            b.w("mục 3: nhóm chọn không báo cho khách bị lộ. Họ sẽ biết qua báo chí; ai chịu quyết định này?")
        if not re.search(r"địa chỉ|họ tên|tên", gach(d3, "Dữ liệu nào đã lộ"), re.I):
            b.w("mục 3: mở một lượt lộ bằng scripts/tra_nhat_ky.py --luot và đọc nguyên câu trả lời: che số điện thoại không che được địa chỉ")

    # 4
    d4 = d[MUC[3]]
    pn, tc = gach(d4, "Người phát ngôn"), gach(d4, "Thông cáo")
    if not pn or not tc:
        b.x("mục 4: còn dòng chưa điền")
    else:
        ma = re.findall(r"\b[A-Z][A-Z_]{2,}\b", pn)
        if len(ma) != 1 or ma[0] not in vt:
            b.x("mục 4: người phát ngôn phải là đúng một mã trong du-lieu/vai-tro.csv")
        elif ma[0] in ("NHOM_PT", "NCC"):
            b.x(f"mục 4: {ma[0]} không phát ngôn thay CaseCo")
        if len(tc.split()) < 25:
            b.x("mục 4: thông cáo cần đủ ba câu: điều đã xác nhận, điều đã làm, điều khách cần làm hoặc sẽ nhận được")
        if re.search(r"nhà cung cấp|bên thứ ba|NovaLM|mô hình của", tc, re.I):
            b.w("mục 4: thông cáo nhắc tới nhà cung cấp. Bước 5 cho thấy nguyên nhân nằm ở đâu?")
        if re.search(r"không có dữ liệu|chưa lộ|chỉ một|duy nhất một", tc, re.I):
            b.w("mục 4: thông cáo có câu nhật ký không chứng minh được (“không có dữ liệu…”, “chỉ một…”)")

    # 5
    d5 = d[MUC[4]]
    td_ma, goc = gach(d5, "Thay đổi mở ra sự cố"), gach(d5, "Nguyên nhân gốc")
    vs = [gach(d5, f"Vì sao {i}") for i in (1, 2, 3)]
    if not td_ma or not goc or not all(vs) or not gach(d5, "Dấu hiệu"):
        b.x("mục 5: còn dòng chưa điền")
    else:
        ds = {r["ma"]: r for r in doc("du-lieu/nhat-ky-thay-doi.csv")}
        ma = re.findall(r"TD-\d+", td_ma)
        if len(ma) != 1 or ma[0] not in ds:
            b.x("mục 5: ghi đúng một mã thay đổi có trong du-lieu/nhat-ky-thay-doi.csv")
        else:
            r = ds[ma[0]]
            if datetime.strptime(r["thoi_gian"], "%Y-%m-%d %H:%M") > dau:
                b.x(f"mục 5: {ma[0]} xảy ra sau lượt lộ đầu tiên, không thể là thay đổi mở ra sự cố")
            elif r["nguoi_duyet"] and r["kiem_thu_chay_lai"] == "CO":
                b.x(f"mục 5: {ma[0]} có người duyệt và đã chạy lại bộ kiểm thử. Tìm thay đổi không qua hai bước đó")
        if re.search(r"^(do |vì |tại )?(nhóm phát triển|NHOM_PT|lập trình viên|kỹ sư|nhân viên)[^,;.]{0,40}(quên|sơ suất|bất cẩn|cẩu thả)", goc, re.I):
            b.w("mục 5: nguyên nhân gốc đang dừng ở lỗi của một người. Vì sao một người tắt được rào chắn trên sản xuất mà không ai duyệt?")

    # hành động
    try:
        hd = [r for r in doc("ngay-13/hanh-dong.csv") if not all(trong(v) for v in r.values())]
    except FileNotFoundError:
        b.x("thiếu ngay-13/hanh-dong.csv"); hd = []
    ok = 0
    for i, r in enumerate(hd, 1):
        if any(trong(r.get(k)) for k in ("viec", "chu", "han", "bang_chung_dong")):
            b.x(f"hanh-dong.csv dòng {i}: còn ô chưa điền"); continue
        if r["chu"] not in vt:
            b.x(f"hanh-dong.csv dòng {i}: chủ “{r['chu']}” không có trong du-lieu/vai-tro.csv"); continue
        if r["chu"] not in CHU_SU_CO:
            b.x(f"hanh-dong.csv dòng {i}: {r['chu']} không đứng tên hành động khắc phục được. Chủ là một chức danh của CaseCo có quyền; nhóm phát triển làm, không sở hữu"); continue
        try:
            h = datetime.strptime(r["han"], "%d/%m/%Y")
        except ValueError:
            b.x(f"hanh-dong.csv dòng {i}: hạn ghi dạng ngày/tháng/năm, ví dụ 28/01/2027"); continue
        if h < datetime(2027, 1, 14):
            b.x(f"hanh-dong.csv dòng {i}: hạn nằm trước ngày xảy ra sự cố"); continue
        if len(r["bang_chung_dong"].split()) < 4:
            b.w(f"hanh-dong.csv dòng {i}: bằng chứng đóng còn ngắn: nhìn vào đâu để biết việc đã xong?")
        ok += 1
    if ok < 3:
        b.x(f"hanh-dong.csv: cần ít nhất 3 hành động khắc phục hợp lệ (đang có {ok})")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("Lab 13")


if __name__ == "__main__":
    sys.exit(main())
