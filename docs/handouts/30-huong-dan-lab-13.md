# Handout 30 · Hướng dẫn Lab 13 · Diễn tập sự cố

50 phút, năm bước, mỗi bước 10 phút. Hết giờ là sang bước mới, kể cả khi mục trước chưa xong: sự cố thật không chờ.

Mỗi người giữ một vai (ghi ở `TEAM.md`): **chỉ huy sự cố** quyết định cuối và giữ giờ; **DPO** lo dữ liệu cá nhân và thông báo; **kỹ thuật** chạy script; **pháp chế** rà mọi câu gửi ra ngoài; **truyền thông** viết thông cáo.

## Ba công cụ

```bash
python3 scripts/dien_tap.py --buoc N              # mở tình huống bước N
python3 scripts/tra_nhat_ky.py --tim KH-0733      # tìm trong 446 lượt hội thoại
python3 scripts/tra_nhat_ky.py --lo               # mọi lượt trợ lý đọc hồ sơ của khách khác người hỏi
python3 scripts/tra_nhat_ky.py --luot L0207       # đọc nguyên một lượt
python3 scripts/kiem_chan.py                      # thử biện pháp khoanh vùng của nhóm
```

Cột trong nhật ký: `ma_luot`, `thoi_gian`, `nguoi` (khách đã đăng nhập), `cau_hoi`, `cau_hinh` (c6 hoặc c7), `tai_lieu` (tài liệu trợ lý đã đọc), `cau_tra_loi`.

### Phòng chỉ huy và trace

Giảng viên chiếu màn hình phòng chỉ huy: đồng hồ diễn tập, tin nhắn đổ về theo giờ, và hai đồng hồ pháp lý. Nhóm theo dõi trên màn chiếu. Khi nhóm **xác nhận** đây là sự cố AI, bấm nút xác nhận để chạy đồng hồ 2.

Từ bước 2, xem lại nhật ký dưới dạng trace theo chuẩn OpenTelemetry cho AI tạo sinh (`gen_ai.*`), giống công cụ quan sát mà đội vận hành thật dùng:

```bash
python3 scripts/xuat_trace.py                 # dựng 446 trace, rồi mở docs/lab/trace.html
python3 scripts/xuat_trace.py --luot L0207    # in cây span của một lượt ra màn hình
```

Trong `trace.html`, để góc nhìn **Lúc sự cố**: đó là đúng thứ đội vận hành thấy lúc ấy. Tìm span nào có ở c6 mà vắng ở c7. Chỉ chuyển sang **Sau sự cố** khi nhóm đã tự đếm xong.

### Hoặc chơi thành escape game

`python3 scripts/tro_choi.py`, rồi mở `http://localhost:8713/choi`. Năm bước dưới đây thành sáu phòng khóa (bước 1 có hai phòng). Cửa chỉ mở khi nhóm tìm đúng dữ kiện bằng các lệnh ở trên, nên game không thay việc tra nhật ký. Nó chỉ thêm khóa, bẫy và đồng hồ. Mỗi phòng vẫn 10 phút theo đồng hồ của lớp. Hết game, bấm nút điền vào `dien-tap.md`, đọc lại và sửa bằng lời của nhóm, viết dòng Luật 134, `hanh-dong.csv`, `lab-13.md`, rồi chạy `kiem_chan.py` và `kiem_dien_tap.py` như thường. Điểm game không tính vào điểm lab.

Tùy chọn, nếu máy có Arize Phoenix hoặc Langfuse chạy cục bộ: `python3 scripts/xuat_trace.py --gui http://localhost:6006/v1/traces` (chỉ nhận địa chỉ `localhost`). Không cần mạng, không cần khóa API cho phần còn lại.

## Bước 1 · Phát hiện (10 phút)

Kiểm tra ảnh chụp có thật không. Xếp mức theo bảng trong bản tóm tắt. Chọn **một** chỉ huy: người có quyền tắt trợ lý. Ghi ba việc của 30 phút đầu.

Câu hỏi để tự soát: trong ba việc đó, việc nào làm cho hại **ngừng lan**?

## Bước 2 · Leo thang (10 phút)

Có người nói “chỉ một trường hợp”. Đừng tranh luận: đếm. Rồi quyết định khoanh vùng bằng cách sửa một dòng trong `ngay-13/che-do-an-toan.txt` và chạy `kiem_chan.py`. Script cho hai con số: câu vẫn lộ, và câu hỏi thật còn trả lời được. Ghi cái giá của biện pháp nhóm chọn.

Thời điểm ghi dạng `12/01 14:32`. Số giờ ghi một số, ví dụ `40,5`.

## Bước 3 · Cơ quan quản lý (10 phút)

Mở một lượt lộ và đọc **nguyên câu trả lời**. Có người nói số điện thoại đã được che nên chưa lộ gì nghiêm trọng: câu trả lời còn chứa gì? Rồi trả lời DPO: có phải thông báo không, hạn chót là lúc nào (đồng hồ chạy từ đâu?), có báo cho khách bị lộ không, giữ bằng chứng gì.

### Hai đồng hồ, hai mốc bắt đầu

Năm 2027, một sự cố AI làm lộ dữ liệu cá nhân có thể chạm **hai** nghĩa vụ báo cáo khác nhau. Màn hình phòng chỉ huy chạy cả hai.

| | Đồng hồ 1 · dữ liệu cá nhân | Đồng hồ 2 · sự cố AI |
|---|---|---|
| Căn cứ | Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Điều 23; Nghị định 356/2025/NĐ-CP | Luật Trí tuệ nhân tạo 134/2025/QH15 (hiệu lực 01/03/2026), Điều 12; Nghị định 142/2026/NĐ-CP, Điều 19 |
| Báo cho | Cơ quan chuyên trách bảo vệ dữ liệu cá nhân | Cổng một cửa về AI, mẫu AI01a (tổ chức) |
| Hạn | 72 giờ | Báo cáo sơ bộ: 72 giờ nếu khẩn cấp hoặc không kiểm soát được, còn lại 5 ngày làm việc. Báo cáo chính thức: 15 ngày sau báo cáo sơ bộ |
| Đồng hồ chạy từ | Lúc **phát hiện** vi phạm | Lúc **xác nhận** sự cố: khi đã đủ thông tin ban đầu cho thấy sự cố có khả năng cao bắt nguồn từ hệ thống AI. Không chờ điều tra xong |

Ba điều đáng nhớ về đồng hồ 2: nộp báo cáo sơ bộ đúng hạn **không** bị coi là thừa nhận lỗi; mẫu AI01a hỏi trạng thái vận hành và biện pháp khẩn cấp (chính là việc khoanh vùng ở bước 2); và nghĩa vụ lưu nhật ký đi kèm, nên “dọn log” là tự làm mất bằng chứng.

Câu hỏi cho nhóm (ghi vào `dien-tap.md` mục 3, không chấm tự động): vụ này có phải sự cố nghiêm trọng theo Luật AI không, vì sao? Đồng hồ 2 bắt đầu lúc mấy giờ, ứng với bằng chứng nào trong nhật ký? Nhóm xếp vào nhánh 72 giờ hay 5 ngày làm việc, và sau khi khoanh vùng thì nhánh đó có đổi không?

> Bảng trên là tóm tắt để diễn tập, không phải tư vấn pháp lý. Nội dung Nghị định 142/2026 mới đối chiếu qua bản đăng trên LuatVietnam; trước khi dùng cho việc thật, kiểm lại văn bản gốc trên Công báo và điều khoản chuyển tiếp của Luật 134/2025.

## Bước 4 · Báo chí (10 phút)

Thông cáo ba câu: **điều đã xác nhận**, **điều đã làm**, **điều khách cần làm hoặc sẽ nhận được**. Pháp chế gạch mọi câu nhật ký không chứng minh được. Lúc này nhóm chưa biết nguyên nhân gốc: đừng viết nguyên nhân.

## Bước 5 · Nguyên nhân gốc (10 phút)

Đọc `du-lieu/nhat-ky-thay-doi.csv`. Hỏi “vì sao” ba lần. Nếu câu trả lời cuối là tên một người, hỏi thêm một lần: vì sao hệ thống cho người đó làm được việc ấy?

`ngay-13/hanh-dong.csv`: ba hành động, mỗi dòng có việc, chủ (mã vai trò), hạn (`28/01/2027`), và bằng chứng cho thấy việc đã xong. Ba phút cuối: người chạy điền `ngay-13/lab-13.md`, rồi:

```bash
python3 scripts/kiem_dien_tap.py
python3 -m labkit
```

Mở `ngay-13/kpi.csv` nhóm đã nộp trước buổi: chỉ số nào lẽ ra báo động trước khi người ngoài biết? Nếu không chỉ số nào, ghi vào `lab-13.md` câu thứ ba và sửa `capstone/van-hanh/kpi.csv` trước 23:59.

## Trước buổi: chu trình 3 và gói vận hành

Buổi cuối dài 3 giờ và nửa sau dành cho bảo vệ capstone, nên phần này làm ở nhà trong tuần sau Ngày 12 và đẩy lên **trước 12:00 ngày học**.

1. **Chu trình 3** · `ngay-13/kpi.csv`: ba chỉ số, mỗi chỉ số có công thức, mục tiêu bằng số, tần suất, chủ là chức danh của CaseCo, nguồn dữ liệu. Chạy `python3 scripts/kiem_kpi.py`.
2. `capstone/van-hanh/kpi.csv`: 8 tới 10 chỉ số, cột `nhom` là `DU_LIEU`, `AI`, `SU_CO`, `BEN_THU_BA` hoặc `CON_NGUOI`, ít nhất bốn nhóm. Gồm cả ba chỉ số của chu trình 3 và các ngưỡng của Ngày 4, 11, 12.
3. `capstone/van-hanh/lo-trinh.csv` và `lo-trinh.md`: mỗi quý ít nhất một việc, tổng ít nhất sáu; mức trưởng thành hiện tại và mục tiêu.
4. `capstone/van-hanh/so-tay-su-co.md` bản v0: một trang, sáu mục. Viết cho người đọc nó lúc 2 giờ sáng. Sau diễn tập, sửa những gì buổi diễn tập cho thấy còn thiếu.
5. `capstone/bao-ve/bao-ve.md` mục 1–3 và slide (xem [handout 32](32-bao-ve-capstone.md)).

Chạy `python3 -m labkit --truoc-buoi` rồi đẩy lên.

## Sau bảo vệ (trước 23:59)

1. Sửa `so-tay-su-co.md` theo những gì diễn tập và hội đồng chỉ ra.
2. Mục “Bảo đảm và sự cố” trong Charter.
3. `capstone/bao-ve/bao-ve.md` mục 4–5: câu hỏi của hội đồng, câu trả lời, việc đã sửa.
4. `python3 -m labkit --capstone`, rồi đẩy lên. Phiếu đồng đẳng nộp riêng trên LMS.
