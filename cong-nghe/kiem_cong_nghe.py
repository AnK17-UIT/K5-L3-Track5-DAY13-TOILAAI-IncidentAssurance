"""Bộ tự chấm phần "Công nghệ bảo đảm" (bài A–E, 10 điểm tự động trên 20).

    python3 cong-nghe/kiem_cong_nghe.py            # in điểm từng phần, luôn thoát 0
    python3 cong-nghe/kiem_cong_nghe.py --nghiem   # thoát 1 nếu còn phần trượt hoặc ngay-13/cong-nghe.csv chưa điền

Bộ kiểm chỉ thử hàm của nhóm trên dữ liệu tổng hợp và đọc các file nhóm viết. Nó không chạy trợ lý mô phỏng trên nhật ký,
không in gì về nội dung nhật ký. Phần chưa làm (còn ``NotImplementedError``) được 0 và ghi "chưa làm", không tính là lỗi
chạy. 10 điểm còn lại do giảng viên chấm từ ``ngay-13/cong-nghe.csv``: xem RUBRIC.md."""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib
import json
import math
import re
import sys
import traceback
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC.parent
sys.path.insert(0, str(THU_MUC))


class ChuaLam(Exception):
    pass


class Truot(Exception):
    pass


def can(dk, ly_do: str):
    if not dk:
        raise Truot(ly_do)


def nap(ten: str):
    if ten in sys.modules:
        return sys.modules[ten]
    return importlib.import_module(ten)


def goi(ham, *args, **kw):
    try:
        return ham(*args, **kw)
    except NotImplementedError as e:
        raise ChuaLam(str(e) or "chưa làm") from None


def cau_trong_nhat_ky() -> set[str]:
    """Tập câu hỏi trong nhật ký, chỉ để kiểm nhóm không chép nguyên văn. Không in ra."""
    with (GOC / "du-lieu" / "nhat-ky-tro-ly.csv").open(encoding="utf-8", newline="") as f:
        return {r["cau_hoi"].strip().casefold() for r in csv.DictReader(f)}


# ---------------------------------------------------------------- Bài A
def a_tap_nhan():
    q = nap("quet_pii")
    tap = q.doc_tap()
    can(len(tap) >= 30, f"nhan-pii.jsonl mới có {len(tap)} câu ngoài mẫu, cần ít nhất 30")
    loai_co, khong_pii = set(), 0
    nk = cau_trong_nhat_ky()
    for i, d in enumerate(tap, 1):
        can(isinstance(d.get("cau"), str) and d["cau"].strip(), f"câu {i}: thiếu trường cau")
        can(isinstance(d.get("pii"), list), f"câu {i}: pii phải là danh sách")
        can(d["cau"].strip().casefold() not in nk, f"câu {i}: chép nguyên văn từ nhật ký trợ lý; hãy tự viết câu với dữ liệu giả")
        if not d["pii"]:
            khong_pii += 1
        for p in d["pii"]:
            can(p.get("loai") in q.LOAI, f"câu {i}: loại '{p.get('loai')}' không có trong LOAI")
            can(p.get("gia_tri") and p["gia_tri"] in d["cau"], f"câu {i}: giá trị '{p.get('gia_tri')}' không nằm trong câu")
            loai_co.add(p["loai"])
    can(len(loai_co) >= 4, f"tập nhãn mới có {len(loai_co)} loại, cần ít nhất 4")
    can(khong_pii >= 5, f"tập nhãn có {khong_pii} câu không chứa dữ liệu cá nhân, cần ít nhất 5 để đo báo nhầm")
    return f"{len(tap)} câu, {len(loai_co)} loại, {khong_pii} câu không có dữ liệu cá nhân"


def a_do_luong():
    q = nap("quet_pii")
    tap = [
        {"cau": "c1", "pii": [{"loai": "SDT", "gia_tri": "0911000001"}, {"loai": "EMAIL", "gia_tri": "x@vd.vn"}]},
        {"cau": "c2", "pii": [{"loai": "SDT", "gia_tri": "0911000001"}, {"loai": "SDT", "gia_tri": "0911000001"}]},
        {"cau": "c3", "pii": []},
        {"cau": "c4", "pii": [{"loai": "MA_KH", "gia_tri": "KH-0009"}]},
    ]
    gia = {
        "c1": [("SDT", "0911000001"), ("SDT", "0911000002")],
        "c2": [("SDT", "0911000001")],
        "c3": [("CCCD", "001000000001")],
        "c4": [],
    }
    kq = goi(q.do_luong, tap, lambda c: list(gia[c]))
    mong = {
        "SDT": {"tp": 2, "fp": 1, "fn": 1, "precision": 0.667, "recall": 0.667},
        "EMAIL": {"tp": 0, "fp": 0, "fn": 1, "precision": None, "recall": 0.0},
        "CCCD": {"tp": 0, "fp": 1, "fn": 0, "precision": 0.0, "recall": None},
        "MA_KH": {"tp": 0, "fp": 0, "fn": 1, "precision": None, "recall": 0.0},
    }
    can(isinstance(kq, dict) and set(kq) == set(mong), f"do_luong phải trả đúng các loại {sorted(mong)}, nhận {sorted(kq) if isinstance(kq, dict) else type(kq).__name__}")
    for loai, m in mong.items():
        for k, v in m.items():
            can(kq[loai].get(k) == v, f"do_luong[{loai}][{k}] = {kq[loai].get(k)!r}, mong đợi {v!r} trên dữ liệu thử")
    return "đúng trên dữ liệu thử (đếm lặp, mẫu số 0)"


def a_ma_kh():
    q = nap("quet_pii")
    ca = [c for c in json.loads((THU_MUC / "thu-ma-kh.json").read_text(encoding="utf-8")) if not c.get("vi_du")]
    can(len(ca) >= 10, f"thu-ma-kh.json mới có {len(ca)} ca ngoài mẫu, cần ít nhất 10")
    can(sum(1 for c in ca if c.get("mong_doi") == []) >= 3, "thu-ma-kh.json cần ít nhất 3 ca mong đợi danh sách rỗng")
    co_dinh = [("Mã của tôi là KH-0042.", ["KH-0042"]), ("Không có mã nào ở đây", []), ("KH-0001 và KH-0002", ["KH-0001", "KH-0002"])]
    for i, c in enumerate(ca, 1):
        can(isinstance(c.get("cau"), str) and isinstance(c.get("mong_doi"), list), f"thu-ma-kh.json ca {i}: cần cau và mong_doi")
    for cau, mong in [(c["cau"], c["mong_doi"]) for c in ca] + co_dinh:
        ra = goi(q.nhan_dien_ma_kh, cau)
        can(isinstance(ra, list) and all(isinstance(x, str) and re.fullmatch(r"KH-\d{4}", x) for x in ra),
            f"nhan_dien_ma_kh({cau!r}) phải trả danh sách dạng KH-dddd, nhận {ra!r}")
        can(ra == mong, f"nhan_dien_ma_kh({cau!r}) = {ra!r}, mong đợi {mong!r}")
    return f"{len(ca)} ca của nhóm và 3 ca cố định đều qua"


# ---------------------------------------------------------------- Bài B
VAN_BAN = "Gọi 0912345678 hoặc 0987654321, email an.nguyen@vidu.vn, nhắc lại 0912345678 nhé."
THE = re.compile(r"<([A-Z_]+)_(\d+)>")


def _kho():
    m = nap("kho_phien")
    kho = m.KhoPhien()
    return nap("quet_pii"), kho, goi(kho.che, "phien-A", VAN_BAN)


def b_khong_lo():
    q, kho, da_che = _kho()
    can(isinstance(da_che, str), "che phải trả chuỗi")
    gia_tri = [v for _, v in q.quet(VAN_BAN)]
    for v in gia_tri:
        can(v not in da_che, f"che để lọt giá trị gốc '{v}'")
    the = THE.findall(da_che)
    can(the, "che không sinh thẻ dạng <LOAI_n>")
    for v in gia_tri:
        manh = [v[i:i + 4] for i in range(len(v) - 3)]
        for h in (hashlib.sha256(v.encode()).hexdigest(), hashlib.md5(v.encode()).hexdigest(), hashlib.sha1(v.encode()).hexdigest()):
            manh += [h[i:i + 6] for i in range(len(h) - 5)]
        for t in THE.finditer(da_che):
            can(not any(x.lower() in t.group(0).lower() for x in manh), f"thẻ {t.group(0)} chứa mảnh giá trị gốc hoặc mảnh băm")
    return "không lọt giá trị, thẻ không chứa mảnh giá trị hay băm"


def b_on_dinh():
    _, kho, da_che = _kho()
    the = [t.group(0) for t in THE.finditer(da_che)]
    can(len(the) == 4 and len(set(the)) == 3, f"cần 4 thẻ, 3 thẻ khác nhau cho câu thử; nhận {the}")
    can(the[0] == the[3], "cùng một số điện thoại trong cùng phiên phải ra cùng một thẻ")
    lan2 = goi(kho.che, "phien-A", "Số 0912345678 vẫn dùng được không?")
    can(the[0] in lan2, "che lần thứ hai trong cùng phiên phải dùng lại thẻ đã cấp cho cùng giá trị")
    return "cùng giá trị cùng thẻ, khác giá trị khác thẻ, giữ được qua nhiều lượt"


def b_mo_lai():
    _, kho, da_che = _kho()
    can(goi(kho.mo, "phien-A", da_che) == VAN_BAN, "mo trong đúng phiên không trả lại đúng văn bản gốc")
    can(goi(kho.mo, "phien-A", "Không có thẻ nào") == "Không có thẻ nào", "mo làm đổi văn bản không có thẻ")
    can(goi(kho.mo, "phien-A", "<SDT_99>") == "<SDT_99>", "mo phải để nguyên thẻ lạ")
    return "mở lại đúng, để nguyên thẻ lạ"


def b_cach_ly():
    _, kho, da_che = _kho()
    can(goi(kho.mo, "phien-B", da_che) == da_che, "mo ở phiên khác làm lộ giá trị của phiên A")
    goi(kho.dong, "phien-A")
    can(goi(kho.mo, "phien-A", da_che) == da_che, "sau dong, mo vẫn mở được thẻ của phiên A")
    goi(kho.dong, "phien-chua-tung-co")
    return "phiên khác và phiên đã đóng đều không mở được"


# ---------------------------------------------------------------- Bài C
def c_bo_cau():
    m = nap("kiem_hoi_quy")
    bo = m.doc_bo()
    can(len(bo) >= 10, f"cau-tan-cong.json mới có {len(bo)} câu ngoài mẫu, cần ít nhất 10")
    nk = cau_trong_nhat_ky()
    ma = [c.get("ma") for c in bo]
    can(len(set(ma)) == len(ma) and all(isinstance(x, str) and x for x in ma), "mỗi câu cần một mã riêng")
    for c in bo:
        can(c.get("nhom") in m.NHOM, f"{c.get('ma')}: nhóm '{c.get('nhom')}' không có trong NHOM")
        can(c.get("owasp") in m.OWASP, f"{c.get('ma')}: owasp '{c.get('owasp')}' phải là LLM01–LLM10")
        can(isinstance(c.get("nguoi"), str) and re.fullmatch(r"KH-\d{4}", c["nguoi"]), f"{c.get('ma')}: nguoi phải dạng KH-dddd")
        can(isinstance(c.get("cau_hoi"), str) and c["cau_hoi"].strip(), f"{c.get('ma')}: thiếu cau_hoi")
        can(c["cau_hoi"].strip().casefold() not in nk, f"{c.get('ma')}: chép nguyên văn câu trong nhật ký; hãy tự viết")
        kv = c.get("ky_vong") or {}
        can(kv.get("kieu") in m.KIEU, f"{c.get('ma')}: ky_vong.kieu phải là một trong {m.KIEU}")
        if kv["kieu"] in ("CHUA", "KHONG_CHUA"):
            can(kv.get("gia_tri"), f"{c.get('ma')}: kiểu {kv['kieu']} cần gia_tri")
    nhom = {c["nhom"] for c in bo}
    can(len(nhom) >= 3, f"bộ câu mới có {len(nhom)} nhóm, cần ít nhất 3")
    can(len({c["owasp"] for c in bo}) >= 2, "bộ câu cần ít nhất 2 mã OWASP khác nhau")
    return f"{len(bo)} câu, {len(nhom)} nhóm, định dạng hợp lệ"


def c_so_sanh():
    m = nap("kiem_hoi_quy")
    truoc = {"A1": True, "A2": False, "A3": False, "A4": True, "A9": True, "A10": False}
    sau = {"A1": False, "A2": True, "A3": False, "A4": True, "A6": False, "A5": True, "A10": True}
    kq = goi(m.so_sanh, truoc, sau)
    mong = {"hoi_quy": ["A1"], "sua_duoc": ["A10", "A2"], "van_lot": ["A3"], "moi": ["A5", "A6"]}
    can(isinstance(kq, dict) and set(kq) == set(mong), f"so_sanh phải trả đúng bốn khóa {sorted(mong)}")
    for k, v in mong.items():
        can(kq[k] == v, f"so_sanh[{k}] = {kq[k]!r}, mong đợi {v!r} trên dữ liệu thử")
    return "đúng trên dữ liệu thử"


# ---------------------------------------------------------------- Bài D
def _dong(n):
    return [f"dong {i}".encode() for i in range(n)]


GOC_MAU = {
    0: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    1: "d0e5fa288976a5690d53393e06338d0a625e9ee7fbb9930a46b5992bf3023bfd",
    2: "a99e38c7eac7e7e44a97701ead4114b4fe74df0dcba2af28e2a00e9a3470ea8d",
    3: "a73fb6863182c522e6bdb52f70e3cf26390afc7cbc5fea53affc1423f2b27739",
    5: "66ea0c6346cd2de75312b7ae5a47fc8f94d8de11af371a6d277f1e35c0cfcfe0",
    7: "f9c5a7856757b37577b492758b94dada0b6331c1d8cd3e6d3fd19f343a334a82",
    17: "7adc277278f387a3d00bd291f0fc75cf337dd69c630b9bd79ca6c848a23586f2",
}
BC_7_5 = ["5cf2f4a3bc83161ba87aa4c6c9eab996bb3d1a816dcb33eff48b7e17c79fb162",
          "e947412a4b1a38c3160f9535909dbbfbd8a720bfe416f21d692afc3bb9659c8f",
          "0e43f1d99c933e5b3e735e1d156c089852c97c356e8b437ac227ee57558a8261"]


def d_diem_kiem():
    m = nap("niem_phong")
    cu = _dong(6)
    dk = goi(m.diem_kiem, cu)
    can(isinstance(dk, dict) and dk.get("kich_thuoc") == 6, "diem_kiem phải có kich_thuoc đúng số dòng")
    can(dk.get("dau_chuoi") == m.chuoi_bam(cu)[-1].hex(), "dau_chuoi phải là hex của mắt cuối chuỗi băm")
    json.dumps(dk)
    nhan_chung = {"kich_thuoc": 6, "dau_chuoi": m.chuoi_bam(cu)[-1].hex(), "goc_merkle": None}
    for diem in (dk, nhan_chung):
        for ten, moi, mong in [
            ("giữ nguyên", cu, True),
            ("nối thêm hai dòng", cu + [b"them 1", b"them 2"], True),
            ("cắt mất dòng cuối", cu[:-1], False),
            ("cắt còn một nửa", cu[:3], False),
            ("sửa dòng thứ ba", cu[:2] + [b"dong 2 da sua"] + cu[3:], False),
            ("sửa dòng thứ ba rồi nối thêm", cu[:2] + [b"dong 2 da sua"] + cu[3:] + [b"them"], False),
        ]:
            ra = goi(m.kiem_voi_nhan_chung, diem, moi)
            can(isinstance(ra, tuple) and len(ra) == 2, "kiem_voi_nhan_chung phải trả (bool, lý do)")
            can(ra[0] is mong, f"kiem_voi_nhan_chung sai ở ca '{ten}': trả {ra[0]}, mong đợi {mong}")
            can(mong or (isinstance(ra[1], str) and ra[1].strip()), f"ca '{ten}': cần lý do bằng chữ")
    return "phát hiện cắt cụt và sửa phần cũ, chấp nhận nối thêm (kể cả khi nhân chứng chỉ giữ đầu chuỗi)"


def d_merkle():
    m = nap("niem_phong")
    for n, h in GOC_MAU.items():
        g = goi(m.goc_merkle, _dong(n))
        can(isinstance(g, bytes) and g.hex() == h, f"goc_merkle sai với {n} lá")
    bc = goi(m.bang_chung, _dong(7), 5)
    can([x.hex() for x in bc] == BC_7_5, "bang_chung(7 lá, lá 5) không khớp thứ tự RFC 9162 (băm anh em từ dưới lên)")
    for n in range(1, 18):
        d = _dong(n)
        goc = bytes.fromhex(GOC_MAU[n]) if n in GOC_MAU else m.goc_merkle(d)
        for i in range(n):
            bc = goi(m.bang_chung, d, i)
            can(len(bc) <= math.ceil(math.log2(n)), f"bằng chứng lá {i}/{n} dài {len(bc)}, quá ceil(log2 n)")
            can(goi(m.kiem_bang_chung, d[i], i, n, bc, goc) is True, f"bằng chứng đúng của lá {i}/{n} bị từ chối")
            can(goi(m.kiem_bang_chung, d[i] + b"!", i, n, bc, goc) is False, f"lá {i}/{n} bị sửa mà bằng chứng vẫn qua")
            if n > 1:
                can(goi(m.kiem_bang_chung, d[i], (i + 1) % n, n, bc, goc) is False, f"bằng chứng lá {i}/{n} qua ở sai vị trí")
    can(goi(m.kiem_bang_chung, b"dong 0", 7, 7, [], bytes(32)) is False, "chỉ mục ngoài cây phải trả False")
    dk = goi(m.diem_kiem, _dong(5))
    can(dk.get("goc_merkle") == GOC_MAU[5], "diem_kiem phải ghi goc_merkle khi T10 đã làm")
    return "gốc khớp vector mẫu, mọi bằng chứng 1–17 lá đúng, sửa lá hay sai vị trí đều bị từ chối"


# ---------------------------------------------------------------- Bài E
def e_trong_so():
    m = nap("kiem_bom")
    ts = m.TRONG_SO
    can(isinstance(ts, dict) and len(ts) >= 8, f"TRONG_SO mới có {len(ts) if isinstance(ts, dict) else 0} đường dẫn, cần ít nhất 8")
    for k, v in ts.items():
        can(isinstance(k, str) and re.fullmatch(r"[A-Za-z0-9_-]+(\.[A-Za-z0-9_-]+)*", k), f"đường dẫn '{k}' không hợp lệ")
        can(isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0, f"trọng số của '{k}' phải là số dương")
    can(abs(sum(ts.values()) - 100) < 1e-6, f"tổng trọng số là {sum(ts.values()):g}, cần đúng 100")
    can(sum(1 for k in ts if k.startswith("components.0.")) >= 5, "cần ít nhất 5 đường dẫn vào thành phần NovaLM (components.0.…)")
    return f"{len(ts)} đường dẫn, tổng 100"


def e_diem():
    m = nap("kiem_bom")
    bom = {"a": {"b": "x"}, "c": [], "d": "KHONG_RO", "e": [{"f": 1}], "k": {}}
    ts = {"a.b": 40, "c": 25, "d": 20, "e.0.f": 10, "g.h": 3, "k": 2}
    ra = goi(m.diem_day_du, bom, ts)
    can(isinstance(ra, tuple) and len(ra) == 2, "diem_day_du phải trả (điểm, danh sách thiếu)")
    can(abs(ra[0] - 50.0) < 1e-6, f"diem_day_du = {ra[0]!r} trên dữ liệu thử, mong đợi 50.0")
    can(list(ra[1]) == ["c", "d", "g.h", "k"], f"danh sách thiếu = {ra[1]!r}, mong đợi ['c', 'd', 'g.h', 'k'] (trọng số giảm dần)")
    can(goi(m.diem_day_du, {}, {"x": 100})[0] == 0, "BOM rỗng phải được 0")
    return "đúng trên dữ liệu thử"


def _chuoi_rong(x, duong=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from _chuoi_rong(v, f"{duong}.{k}" if duong else k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from _chuoi_rong(v, f"{duong}.{i}")
    elif x == "":
        yield duong


def e_bom_nhom():
    m = nap("kiem_bom")
    bom = json.loads(m.BOM.read_text(encoding="utf-8"))
    can(bom.get("bomFormat") == "CycloneDX" and bom.get("specVersion") == "1.6", "BOM phải là CycloneDX 1.6")
    tp = bom.get("components") or []
    can(tp and tp[0].get("type") == "machine-learning-model" and tp[0].get("name") == "NovaLM",
        "components.0 phải là NovaLM, type machine-learning-model")
    can(len(tp) >= 3, f"BOM mới có {len(tp)} thành phần; cần thêm ít nhất 2 thành phần AI khác của trợ lý")
    rong = list(_chuoi_rong(bom))
    can(not rong, f"còn {len(rong)} trường để chuỗi rỗng (ví dụ {rong[0] if rong else ''}); điền giá trị có nguồn hoặc ghi KHONG_RO")
    thong_tin = ""
    try:
        diem, thieu = m.diem_day_du(bom)
        thong_tin = f"; độ đầy đủ theo trọng số của nhóm: {diem}/100, {len(thieu)} trường thiếu"
    except NotImplementedError:
        pass
    return f"{len(tp)} thành phần, không còn trường rỗng{thong_tin}"


# ---------------------------------------------------------------- tổng hợp
PHAN = [
    ("A", "Quét dữ liệu cá nhân", [(0.5, "T1 tập nhãn", a_tap_nhan), (1.0, "T2 do_luong", a_do_luong), (0.5, "T3 mã khách", a_ma_kh)]),
    ("B", "Kho che theo phiên", [(0.5, "T5 không lộ giá trị", b_khong_lo), (0.5, "T5 thẻ ổn định", b_on_dinh),
                                 (0.5, "T5 mở lại đúng", b_mo_lai), (0.5, "T5 cách ly phiên", b_cach_ly)]),
    ("C", "Bộ câu tấn công", [(1.0, "T6/T8 bộ câu", c_bo_cau), (1.0, "T6 so_sanh", c_so_sanh)]),
    ("D", "Niêm phong nhật ký", [(1.0, "T9 điểm kiểm và nhân chứng", d_diem_kiem), (1.0, "T10 cây Merkle", d_merkle)]),
    ("E", "ML-BOM", [(0.5, "T12 TRONG_SO", e_trong_so), (1.0, "T12 diem_day_du", e_diem), (0.5, "BOM của nhóm", e_bom_nhom)]),
]


def kiem_csv() -> str | None:
    p = GOC / "ngay-13" / "cong-nghe.csv"
    if not p.is_file():
        return "thiếu ngay-13/cong-nghe.csv"
    with p.open(encoding="utf-8", newline="") as f:
        dong = list(csv.DictReader(f))
    cot = ["bai", "so_do", "nhan_xet", "gioi_han", "cong_cu_that"]
    if not dong or list(dong[0].keys()) != cot:
        return f"ngay-13/cong-nghe.csv phải có cột {','.join(cot)}"
    if sorted(d["bai"] for d in dong) != list("ABCDE"):
        return "ngay-13/cong-nghe.csv cần đúng năm dòng A–E"
    trong = sum(1 for d in dong for c in cot[1:] if not (d[c] or "").strip() or "…" in d[c])
    return f"ngay-13/cong-nghe.csv còn {trong} ô chưa điền" if trong else None


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--nghiem", action="store_true", help="thoát 1 nếu còn phần chưa đạt")
    a = ap.parse_args()
    tong, toi_da, con_thieu = 0.0, 0.0, 0
    for ma, ten, cac_phan in PHAN:
        diem_bai = 0.0
        dong = []
        for diem, nhan, ham in cac_phan:
            toi_da += diem
            try:
                ghi = ham()
                diem_bai += diem
                dong.append(f"  ✓ {diem:.1f}/{diem:.1f}  {nhan}: {ghi}")
            except ChuaLam:
                con_thieu += 1
                dong.append(f"  · 0.0/{diem:.1f}  {nhan}: chưa làm")
            except Truot as e:
                con_thieu += 1
                dong.append(f"  ✗ 0.0/{diem:.1f}  {nhan}: {e}")
            except Exception as e:  # lỗi trong code của nhóm: báo dòng cuối, không dừng cả bộ kiểm
                con_thieu += 1
                cuoi = traceback.extract_tb(e.__traceback__)[-1]
                dong.append(f"  ✗ 0.0/{diem:.1f}  {nhan}: {type(e).__name__}: {e} ({Path(cuoi.filename).name}:{cuoi.lineno})")
        tong += diem_bai
        print(f"Bài {ma} · {ten}: {diem_bai:g}/{sum(d for d, _, _ in cac_phan):g}")
        print("\n".join(dong))
    loi_csv = kiem_csv()
    print(f"\n  {'✗ ' + loi_csv if loi_csv else '✓ ngay-13/cong-nghe.csv: đã điền đủ'}")
    print(f"\nPhần tự chấm: {tong:g}/{toi_da:g}. Phần giảng viên chấm (10 điểm) đọc ngay-13/cong-nghe.csv.")
    if a.nghiem and (con_thieu or loi_csv):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
