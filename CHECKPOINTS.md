# Các chặng và điểm tự kiểm · Ngày 13

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án. Riêng Lab 13 và phiên bảo vệ chạy theo đồng hồ: hết giờ là sang phần mới, kể cả khi phần trước chưa xong, như một sự cố thật.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chu trình 3 · Ba chỉ số | `ngay-13/kpi.csv`: ba dòng | `python3 scripts/kiem_kpi.py` không còn `✗`; mỗi chỉ số có số, có chủ, có nguồn |
| Trước buổi | Capstone · Gói vận hành và slide | `capstone/van-hanh/kpi.csv`, `lo-trinh.csv`, `lo-trinh.md`, `so-tay-su-co.md` v0; `capstone/bao-ve/bao-ve.md` mục 1–3; slide | `python3 -m labkit --truoc-buoi` in `Sẵn sàng vào buổi`. Đã tập 7 phút với một nhóm khác |
| 0:05–0:20 | Chu trình 1 · Phân loại sự cố | `ngay-13/phan-loai-su-co.csv`: R1–R4 | `python3 scripts/kiem_phan_loai.py` không còn `✗`; nhóm nói được vì sao R2 phải tới DPO ngay |
| 0:20–0:35 | Chu trình 2 · Hợp đồng | `ngay-13/dieu-khoan-thieu.csv`: ít nhất ba dòng | `python3 scripts/kiem_hop_dong.py` không còn `✗`; mỗi điều khoản có một câu đưa vào hợp đồng được |
| 0:35–0:45 | Lab 13 · Bước 1 · Phát hiện | mục 1 | Mức, một chỉ huy, ba việc trong 30 phút đầu |
| 0:45–0:55 | Lab 13 · Bước 2 · Leo thang | mục 2, `che-do-an-toan.txt`, `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.md` | Số lượt lộ và số khách khớp nhật ký; thử lại ra 0 câu còn lộ; nhóm nói được cái giá của biện pháp |
| 0:55–1:05 | Lab 13 · Bước 3 · Thông báo | mục 3 | Nhóm nêu được dữ liệu nào đã lộ dù có che; hạn chót tính từ lúc phát hiện |
| 1:05–1:15 | Lab 13 · Bước 4 · Truyền thông | mục 4 | Thông cáo ba câu, mỗi câu nhật ký chứng minh được |
| 1:15–1:25 | Lab 13 · Bước 5 · Nguyên nhân gốc | mục 5, `hanh-dong.csv`, `lab-13.md` | Mã thay đổi; nguyên nhân gốc không phải tên một người; ba hành động có chủ, hạn, bằng chứng; chỉ ra chỉ số nào trong `kpi.csv` lẽ ra báo động trước. `python3 -m labkit` in `Sẵn sàng nộp` |
| 1:25–1:30 | Nghỉ · Slide “1 phút sự cố” | Slide 1 đã thay | Slide nói được framework của nhóm lẽ ra bắt sự cố ở đâu |
| 1:30–2:42 | Bảo vệ capstone (12′ mỗi nhóm) | Phiên bảo vệ; ghi chép hỏi đáp | Dừng trong 7 phút; trả lời được câu hỏi trách nhiệm bằng file trong repo |
| Trước 23:59 | Capstone · Bản cuối | `so-tay-su-co.md` đã sửa, mục “Bảo đảm và sự cố” trong Charter, `bao-ve.md` mục 4–5; phiếu đồng đẳng trên LMS | `python3 -m labkit --capstone` in `Sẵn sàng nộp cả phần capstone` |
| Trước 23:59 | Công nghệ bảo đảm · Bài A–E | `cong-nghe/` (năm bài), `ngay-13/cong-nghe.csv`. Bài C chỉ làm sau Bước 5 | `python3 -m labkit --cong-nghe` in `Sẵn sàng nộp phần công nghệ bảo đảm`; `python3 cong-nghe/kiem_cong_nghe.py` cho điểm tự chấm /10 |
