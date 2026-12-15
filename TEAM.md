# TEAM · Track 5 · Day 13

- **Tên nhóm** TOILAAI
- **Lớp** VinUni AI Thực Chiến K5 · Level 3–4 · Track 5 (Data and AI Governance)
- **Nhóm đọc chéo gói bảo đảm của chúng tôi** Chưa ghép cặp cố định (đã rà soát chéo nội bộ nhóm qua PR #1–#5)

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | AnK17-UIT | | | Chỉ huy, tổng hợp capstone, slide, bài C |
| 2 | double-n-021 | | | Kỹ thuật, lộ trình, bài D |
| 3 | Jay-Gabriel | | | DPO, KPI, bài A |
| 4 | thbao4545 | | | Pháp chế kiêm truyền thông, sổ tay, bài B và E |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy | Kiểm tra chéo |
|---|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | Jay-Gabriel | double-n-021 | thbao4545 | AnK17-UIT |
| Chu trình 2 · Hợp đồng nhà cung cấp | thbao4545 | AnK17-UIT | double-n-021 | Jay-Gabriel |
| Chu trình 3 · Ba chỉ số (trước buổi) | Jay-Gabriel | thbao4545 | AnK17-UIT | double-n-021 |
| Lab 13 | AnK17-UIT | Jay-Gabriel | double-n-021 | thbao4545 |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | AnK17-UIT |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | Jay-Gabriel |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | double-n-021 |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | thbao4545 |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | thbao4545 |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | AnK17-UIT |
| Hiện trạng và rủi ro của CaseCo | 1 phút | double-n-021 |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | thbao4545 |
| Năm ưu tiên | 1 phút | double-n-021 |
| Chi phí và chỉ số | 1 phút | Jay-Gabriel |
| Quyết định cần lãnh đạo ký | 1 phút | AnK17-UIT |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | Jay-Gabriel |

## Kế hoạch làm song song

### Trước 12:00 ngày học · giờ Việt Nam

Cả bốn chạy `git switch main`, `git pull --ff-only origin main`, `python3 check_setup.py` và đọc [tóm tắt](du-lieu/tom-tat-su-co.md). Chỉ mở tình huống theo giờ lớp.

| Người | Bắt đầu ngay | Sau khi An đẩy capstone Ngày 12 |
|---|---|---|
| AnK17-UIT | Ghép capstone Ngày 12, giữ mục Ngày 13 trong Charter và thư mục `bao-ve/`. Push riêng lần ghép này và báo nhóm | Tổng hợp 3 điểm không khớp và cách sửa, hoàn tất `capstone/bao-ve/bao-ve.md` mục 1–3, đưa slide hoặc link vào cùng thư mục |
| double-n-021 | Rà sản phẩm ngày 1–4, phác 5 ưu tiên và chi phí | Viết `lo-trinh.csv` và `lo-trinh.md`, gửi ưu tiên và chi phí cho Jay-Gabriel và An |
| Jay-Gabriel | Rà ngày 5–8, viết 3 KPI vào `ngay-13/kpi.csv`, An chạy `python3 scripts/kiem_kpi.py` | Viết `kpi.csv` trong gói vận hành gồm 8–10 KPI thuộc ít nhất 4 nhóm, giữ đủ 3 KPI trên |
| thbao4545 | Rà ngày 9–12, phác quy trình sự cố, hẹn nhóm tập thử | Viết `so-tay-su-co.md` v0, đối chiếu vai trò với Charter |

Các file vận hành nằm trong `capstone/van-hanh/`. Trong lúc An ghép, soạn nháp ngoài repo. Pull bản ghép trước khi sửa capstone. Mỗi người rà gửi An một điểm lệch kèm đường dẫn, cách sửa và nội dung phần mình nói. An ghép slide, cả nhóm tập 7 phút với nhóm khác, hỏi chéo 3 câu mỗi bên. Mục tiêu 11:30 có bản tập, 11:50 An pull, chạy `python3 -m labkit --truoc-buoi` và đẩy bản khóa.

### Tại lớp · tính từ đầu buổi

- 0:05–0:20 Jay-Gabriel ghi `ngay-13/phan-loai-su-co.csv`, thbao4545 chạy `python3 scripts/kiem_phan_loai.py`.
- 0:20–0:35 thbao4545 ghi `ngay-13/dieu-khoan-thieu.csv`, double-n-021 chạy `python3 scripts/kiem_hop_dong.py`.
- 0:35–1:25 theo [đồng hồ 5 bước](CHECKPOINTS.md). An chốt và ghi `ngay-13/dien-tap.md`. double-n-021 chạy script, lưu `che-do-an-toan.txt`, `lab-13.md` trong `ngay-13/` và đẩy toàn bộ `ket-qua/` do script sinh. Jay-Gabriel kiểm số liệu, hạn thông báo và đối chiếu KPI. thbao4545 gửi thông cáo cho An, ghi `ngay-13/hanh-dong.csv` ở bước 5. Push từng phần ngay khi xong để An pull và chạy `python3 -m labkit` cuối lab.
- 1:25–1:30 An chỉ thay slide “1 phút sự cố”. Khi bảo vệ, Jay-Gabriel ghi câu hỏi vào mục 4 rồi push trước khi bàn giao lại file cho An.

### Công nghệ và chốt bài trước 23:59

Theo [handout 33](docs/handouts/33-cong-nghe-bao-dam.md), làm A, B, D, E ngay khi rảnh. Các đường dẫn dưới đây tính từ `cong-nghe/`.

| Người | Bài và file phụ trách | Sau diễn tập |
|---|---|---|
| AnK17-UIT | C **chỉ sau bước 5** · T6, T8 · `cau-tan-cong.json`, `kiem_hoi_quy.py` | Sửa capstone theo phản biện, chốt mục 4–5 của `bao-ve.md` |
| double-n-021 | D · T9–10 · `niem_phong.py`, trao điểm kiểm với nhóm khác, giữ bằng chứng nhận về trong `nhan-chung/` | Tổng hợp kết quả A–E |
| Jay-Gabriel | A · T1–3 · `quet_pii.py`, `nhan-pii.jsonl`, `thu-ma-kh.json` | Cập nhật mục Ngày 13 trong `charter-v0.md` |
| thbao4545 | B · T5 · `kho_phien.py` và E · T12 · `kiem_bom.py`, `novalm-mlbom.json` | Sửa sổ tay theo diễn tập |

Gửi số đo, nhận xét, giới hạn và công cụ từng bài cho double-n-021. Chỉ bạn này ghi `ngay-13/cong-nghe.csv` và chạy `python3 -m labkit --cong-nghe`. An kiểm tra bản chung bằng `python3 -m labkit --capstone`. Cả nhóm đối chiếu [danh sách nộp](SUBMISSION.md). Mỗi người tự nộp link fork và phiếu đồng đẳng riêng trên LMS.

### Đồng bộ trên main

Mỗi lần chỉ `git add` đúng file mình làm, commit, chạy `git pull --rebase origin main` rồi `git push origin main`. Nếu có người vừa push, lặp lại pull và push. Không force push. Điền INDIVIDUAL lần lượt theo STT, pull trước khi sửa.

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @AnK17-UIT

- Việc đã làm: Phân công nhóm, tích hợp [bằng chứng quản trị](capstone/README.md) từ Ngày 1–6 và 9 vào capstone, kiểm tra KPI và chạy lại bài C trên c6, c7 và AN_TOAN. Đối chiếu kết quả với dòng C trong `ngay-13/cong-nghe.csv` và kiểm tra cả bốn mốc bằng labkit.
- Điều học được:

### @thbao4545

- Việc đã làm: Phụ trách Pháp chế kiêm Truyền thông, Sổ tay sự cố (`capstone/van-hanh/so-tay-su-co.md` v0 và cập nhật v1 sau diễn tập `TD-07`), Chu trình 2 hợp đồng nhà cung cấp (`ngay-13/dieu-khoan-thieu.csv` với 7 điều khoản thiếu của NovaLM), Bước 5 sổ hành động khắc phục (`ngay-13/hanh-dong.csv` gồm 5 hành động có chủ/hạn/bằng chứng đóng), soạn thông cáo ba câu Bước 4, Bài B (`cong-nghe/kho_phien.py` đạt 2.0/2.0) và Bài E (`cong-nghe/kiem_bom.py` + `cong-nghe/novalm-mlbom.json` đạt 2.0/2.0, độ đầy đủ 20.0/100 phản ánh đúng 7 trường thiếu cần đòi nhà cung cấp), cập nhật dòng B và E trong `ngay-13/cong-nghe.csv`.
- Điều học được: Hợp đồng nhà cung cấp AI chỉ chia trách nhiệm tài chính giữa hai bên chứ không chuyển nghĩa vụ pháp lý 72 giờ hay trách nhiệm với khách hàng ra khỏi CaseCo; đồng thời kiểm soát kỹ thuật như kho che PII theo phiên (`KhoPhien`) không thể thay thế kiểm soát phân quyền ở lớp truy xuất, và một bản ML-BOM ghi trung thực `KHONG_RO` có giá trị hơn nhiều so với điền cho đẹp vì nó biến điểm mù kỹ thuật thành danh mục điều khoản đàm phán cụ thể.

### @double-n-021

- Việc đã làm: Thực hiện Bài tập Công nghệ D (`cong-nghe/niem_phong.py` theo RFC 9162 đạt 2.0/2.0, tạo điểm kiểm `cong-nghe/diem-kiem.json` cho 447 dòng nhật ký và kiểm thử 4 kịch bản nối thêm/cắt cụt/sửa dòng cũ trên bản sao tạm); soạn lộ trình 12 tháng và giả định ngân sách năm đầu (`capstone/van-hanh/lo-trinh.csv`, `capstone/van-hanh/lo-trinh.md`); chạy tuần tự 5 bước Lab 13 (`scripts/dien_tap.py`, `tra_nhat_ky.py --lo` phát hiện 12 lượt lộ trên 10 khách từ thay đổi `TD-07`), chuyển cấu hình khoanh vùng `ngay-13/che-do-an-toan.txt` sang `AN_TOAN` kiểm thử bằng `scripts/kiem_chan.py` đạt `0/12` lộ và `3/4` câu thật, hoàn thiện `ngay-13/lab-13.md` cùng bằng chứng `ket-qua/`; rà soát, kiểm định và merge PR #1, #2, #4 của `@thbao4545` và PR #3 của `@Jay-Gabriel` vào `main`, đồng thời tổng hợp số đo thực chạy của Bài A, B, D, E vào `ngay-13/cong-nghe.csv`.
- Điều học được: Rào chắn bảo mật trong mô hình hay kết quả kiểm thử 8/8 của tuần trước hoàn toàn mất tác dụng chỉ sau một lần tắt nóng ngoài cổng phê duyệt (`TD-07` tắt `truy_xuat_theo_quyen` mà không có người duyệt hay kiểm thử hồi quy). Ngoài ra, phép đo theo loại trên `quet_pii.py` chứng minh `an_pii` bằng regex tuy che tốt SĐT chuẩn và email nhưng đạt recall `0.000` ở `HO_TEN` và `DIA_CHI`, nên không bao giờ được dựa vào lọc đầu ra hay lời hứa miệng "chỉ một trường hợp" để trì hoãn khoanh vùng (`AN_TOAN`/`TAT`) và giữ hạn 72 giờ theo Điều 23 Luật `91/2025/QH15`.

### @Jay-Gabriel

- Việc đã làm: Mình thực hiện bài A với sự hỗ trợ của AI trong PR #3. Mình dùng 34 câu giả lập để đo precision và recall theo 7 loại dữ liệu cá nhân, đồng thời kiểm tra hàm nhận diện mã khách hàng với 15 ca của nhóm và 3 ca cố định.
- Điều học được: Khi thử `kh-0155`, mình thấy bộ quét trả về `KH-0155` nhưng hàm đo so khớp nguyên văn nên tính một lần báo nhầm và một lần bỏ sót. Mình học được rằng cần tách việc nhận ra mã khách hàng khỏi việc giữ đúng chuỗi gốc khi đánh giá bộ quét.
