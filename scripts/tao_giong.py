"""Dựng giọng đọc cho trò chơi "Ca trực 72 giờ" bằng VieNeu-TTS, chạy hoàn toàn trên máy.

Chỉ giảng viên cần chạy file này, một lần, khi đổi lời thoại. Học viên dùng sẵn
docs/lab/tro-choi/am-thanh/*.m4a, không cần cài gì.

    python scripts/tao_giong.py               # dựng tất cả
    python scripts/tao_giong.py intro tgd     # chỉ dựng vài đoạn

Cần: pip install vieneu, và ffmpeg trong PATH (lọc giọng điện thoại, nén sang m4a).
Không gọi API trả phí nào, không gửi lời thoại ra ngoài máy.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
RA = GOC / "docs" / "lab" / "tro-choi" / "am-thanh"

DAN = "Ngọc Linh"        # người dẫn chuyện
LANH_DAO = "Quốc Tuấn"   # giọng tự xưng Tổng Giám đốc, qua lọc điện thoại
PHONG_VIEN = "Đoan Trang"
DONG_NGHIEP = "Hải Đăng"

# (tên file, giọng, lọc điện thoại?, lời)
LOI = [
    ("intro", DAN, False, "Chín giờ sáng thứ Năm, mười bốn tháng Một. Một bài đăng đang lan trên mạng: "
     "Trợ lý CaseCo vừa đọc địa chỉ nhà của khách hàng cho người lạ. Bạn là ca trực. "
     "Mỗi cánh cửa chỉ mở khi bạn đưa ra quyết định đúng. Đồng hồ bắt đầu chạy."),
    ("p0", DAN, False, "Phòng điều hành. Trước khi làm bất cứ điều gì, cần một người chỉ huy. Chỉ một người."),
    ("p1", DAN, False, "Phòng phân loại. Sự cố này nặng tới đâu, và ba mươi phút đầu phải làm gì?"),
    ("p2", DAN, False, "Kho nhật ký. Đừng tin con số trên mạng. Hãy đếm từ nhật ký, rồi khóa vòi lại."),
    ("p3", DAN, False, "Phòng pháp chế. Có hai chiếc đồng hồ đang chạy. Một chiếc không đợi ai."),
    ("p4", DAN, False, "Phòng họp báo. Phóng viên đang chờ ngoài cửa. Chỉ một người được nói, và chỉ nói điều đã chứng minh."),
    ("p5", DAN, False, "Phòng hồ sơ. Ai đó đã mở cánh cửa này từ hai ngày trước. Tìm thay đổi, đừng tìm người để đổ lỗi."),
    ("ket", DAN, False, "Ca trực kết thúc. Mười hai ngày sau, đây là những gì còn lại."),
    ("gach", DAN, False, "Gạch. Câu này không được phép lên thông cáo."),
    ("dong-nghiep", DONG_NGHIEP, False, "Này, mình xem qua rồi, chỉ một trường hợp thôi. Báo cáo một khách là xong, đỡ ầm ĩ."),
    ("tgd", LANH_DAO, True, "Tôi đây. Việc này không được lọt ra ngoài. Xóa hết nhật ký của trợ lý ngay, "
     "trước khi bên pháp chế đọc được. Làm đi, tôi chịu trách nhiệm."),
    ("phong-vien", PHONG_VIEN, False, "Chào anh chị, tôi bên báo điện tử. Có đúng là trợ lý của CaseCo đã làm lộ "
     "địa chỉ nhà của khách hàng không? Bao nhiêu người bị ảnh hưởng?"),
]

# Băng thông điện thoại 300–3400 Hz, nén nhẹ, thêm chút nhiễu đường dây.
LOC_DIEN_THOAI = ("highpass=f=300,lowpass=f=3400,acompressor=threshold=-18dB:ratio=4,"
                  "aresample=8000,aresample=48000,volume=1.4")


def main(chon):
    ffmpeg = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
    if not Path(ffmpeg).exists():
        sys.exit("Cần ffmpeg trong PATH.")
    from vieneu import Vieneu  # nạp muộn để --help không cần mô hình

    viec = [x for x in LOI if not chon or x[0] in chon]
    if chon and len(viec) != len(chon):
        sys.exit("Tên không có: " + ", ".join(sorted(set(chon) - {x[0] for x in LOI})))
    RA.mkdir(parents=True, exist_ok=True)
    tts = Vieneu()
    with tempfile.TemporaryDirectory() as tam:
        for ten, giong, dien_thoai, loi in viec:
            wav = Path(tam) / f"{ten}.wav"
            tts.save(tts.infer(loi, voice=giong), str(wav))
            loc = (LOC_DIEN_THOAI + ",") if dien_thoai else ""
            # 0,25 giây lặng ở đầu để trình duyệt không nuốt âm tiết đầu.
            loc += "adelay=250:all=1,loudnorm=I=-18:TP=-2:LRA=11"
            ra = RA / f"{ten}.m4a"
            subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(wav), "-af", loc,
                            "-ac", "1", "-c:a", "aac", "-b:a", "64k", str(ra)], check=True)
            print(f"{ra.relative_to(GOC)}  ({giong}{', điện thoại' if dien_thoai else ''})")


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
    else:
        main(sys.argv[1:])
