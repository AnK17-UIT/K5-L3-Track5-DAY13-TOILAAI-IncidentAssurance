# Quy tắc chất lượng cho CDE · Nhóm DA

> Bộ 14 quy tắc phủ đủ sáu chiều chất lượng (Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ), bao phủ các CDE của `chuyen_di` và `thanh_toan`, có quy tắc đối chiếu hai bảng và tách ngoại lệ miễn phí `FREE100`.
> Owner trùng khớp nguyên văn với `capstone/skills/caseco-dq-rule/references/owners.md`. SLA khoanh vùng đồng bộ `capstone/chat-luong/sla.csv` (mức 1: 2 giờ, mức 2: 8 giờ, mức 3: 24 giờ).

### DQ-R01 · Đầy đủ giá cước cho chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · tất cả chuyến có `trang_thai = 'hoan_thanh'` trong kỳ nạp hằng ngày |
| Ngưỡng | 0 dòng thiếu (`gia_cuoc_vnd IS NULL`) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01 · chạy lúc 06:00 hằng ngày sau ETL |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Nhóm Phân tích kinh doanh |
| Phục vụ quyết định | Đối soát giá cước chuyến hoàn thành và báo cáo doanh thu tuần của Giám đốc Kinh doanh |

**Nguồn:** Antigravity, nhóm đối chiếu owners.md và dữ liệu tuần 48 · **Hành động khi trượt:** cách ly

### DQ-R02 · Chính xác miền giá cước chuyến hoàn thành (trừ ngoại lệ miễn phí)

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `trang_thai = 'hoan_thanh'`, giá không âm, loại trừ chuyến có `ma_khuyen_mai = 'FREE100'` |
| Ngưỡng | 0 dòng ngoài miền 5.000–5.000.000 VNĐ |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02 · chạy lúc 06:00 hằng ngày sau ETL |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Trưởng khối Tài chính |
| Phục vụ quyết định | Phát hiện sớm giá cước ghi nhầm đơn vị nghìn đồng trước khi vào đối soát doanh thu |

**Nguồn:** Antigravity, nhóm đối chiếu hợp đồng DAY03 và ngoại lệ FREE100 · **Hành động khi trượt:** cách ly

### DQ-R03 · Hợp lệ danh mục trạng thái chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · toàn bộ bản ghi chuyến đi đầu vào trước bước 1 và bước 4 |
| Ngưỡng | 0 dòng NULL hoặc ngoài danh mục `('hoan_thanh', 'huy')` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03 · chạy lúc 06:00 hằng ngày trước pipeline |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Steward dữ liệu chuyến đi, Giám đốc Kinh doanh và Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Tránh rơi chuyến khỏi `stg_chuyen_di`, bảo vệ tổng doanh thu và đặc trưng chấm điểm tài xế |

**Nguồn:** Antigravity, nhóm đối chiếu danh mục DAY03 và SQL bước 1, 4 · **Hành động khi trượt:** chặn

### DQ-R04 · Nhất quán giữa trạng thái chuyến với thời điểm kết thúc và giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · toàn bộ chuyến đi trong bảng `chuyen_di` |
| Ngưỡng | 0 dòng `hoan_thanh` thiếu `ket_thuc_luc` hoặc `huy` có `gia_cuoc_vnd > 0` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04 · chạy lúc 06:00 hằng ngày sau ETL |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Steward dữ liệu chuyến đi |
| Phục vụ quyết định | Theo dõi sự đồng thuận logic trạng thái chuyến trước khi phân tích vận hành |

**Nguồn:** Antigravity, nhóm duyệt theo quy tắc nghiệp vụ DAY03 · **Hành động khi trượt:** cảnh báo

### DQ-R05 · Đầy đủ mã tài xế cho chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · tất cả chuyến `trang_thai = 'hoan_thanh'` (giữ ngoại lệ chuyến `huy` trước khi có tài xế nhận) |
| Ngưỡng | 0 dòng thiếu (`tai_xe_id IS NULL` hoặc chuỗi rỗng) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05 · chạy lúc 06:00 hằng ngày trước bước 4 |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Bảo vệ tính toán đặc trưng hiệu suất và quyết định thưởng, xếp chuyến tài xế |

**Nguồn:** Antigravity, nhóm đối chiếu ngoại lệ DAY03 · **Hành động khi trượt:** cách ly

### DQ-R06 · Hợp lệ định dạng mã tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · mọi bản ghi có `tai_xe_id` không trống trong `chuyen_di` |
| Ngưỡng | 0 dòng không khớp định dạng `TX` + 4 chữ số (`TX[0-9]{4}`) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06 · chạy lúc 06:00 hằng ngày trước bước 4 |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng nhóm Quản lý tài xế, Steward dữ liệu tài xế và Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Chặn mã tài xế trùng hậu tố `-B` làm tách đôi hồ sơ đặc trưng và thưởng tài xế |

**Nguồn:** Antigravity, nhóm đối chiếu dữ liệu chủ tài xế DAY03 · **Hành động khi trượt:** cách ly

### DQ-R07 · Hợp lệ danh mục kênh đặt xe

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · toàn bộ bản ghi trong `chuyen_di` trước bước 1 |
| Ngưỡng | 0 dòng NULL hoặc ngoài danh mục `('ung_dung', 'doi_tac', 'doanh_nghiep')` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07 · chạy lúc 06:00 hằng ngày trước pipeline |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng Marketing và Nhóm Phân tích kinh doanh |
| Phục vụ quyết định | Tránh tách nhầm nhóm kênh khi tổng hợp doanh thu và phân bổ ngân sách quảng cáo |

**Nguồn:** Antigravity, nhóm đối chiếu danh mục kênh DAY03 · **Hành động khi trượt:** cách ly

### DQ-R08 · Hợp lệ đơn vị tiền tệ thanh toán

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · toàn bộ bản ghi trong `thanh_toan` trước bước 2 và bước 3 |
| Ngưỡng | 0 dòng NULL hoặc khác `'VND'` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08 · chạy lúc 06:00 hằng ngày trước bước 3 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chủ tịch Hội đồng dữ liệu, Giám đốc Kinh doanh và Steward dữ liệu doanh thu |
| Phục vụ quyết định | Chặn lỗi cộng trực tiếp đơn vị nghìn đồng vào `doanh_thu_vnd` trên dashboard doanh thu |

**Nguồn:** Antigravity, nhóm đối chiếu sự cố DQ-1 và hợp đồng · **Hành động khi trượt:** chặn

### DQ-R09 · Hợp lệ miền giá trị số tiền thanh toán thành công

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.so_tien` · các giao dịch có `trang_thai = 'thanh_cong'` trong `thanh_toan` |
| Ngưỡng | 0 dòng NULL, âm, hoặc ghi `don_vi = 'VND'` nhưng `0 < so_tien < 5.000` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09 · chạy lúc 06:00 hằng ngày trước bước 3 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Steward dữ liệu doanh thu và Giám đốc Kinh doanh |
| Phục vụ quyết định | Ngăn giao dịch âm hoặc nhầm đơn vị ngầm (cột `don_vi` ghi `VND` nhưng số tiền theo nghìn đồng) vào doanh thu |

**Nguồn:** Antigravity, nhóm duyệt theo yêu cầu chống đổi đơn vị ngầm · **Hành động khi trượt:** chặn

### DQ-R10 · Nhất quán số tiền thanh toán với giá cước chuyến đi (đối chiếu hai bảng)

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · đối chiếu với `chuyen_di.gia_cuoc_vnd` cho chuyến `hoan_thanh` (`gia_cuoc_vnd >= 5.000`) và thanh toán `thanh_cong` đơn vị `VND` |
| Ngưỡng | 0 dòng có `thanh_toan.so_tien != chuyen_di.gia_cuoc_vnd` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10 · chạy lúc 06:00 hằng ngày sau bước 2 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu doanh thu, Trưởng khối Vận hành và Kế toán |
| Phục vụ quyết định | Phát hiện sai lệch đối soát tiền thu giữa hệ thống thanh toán và ứng dụng đặt xe |

**Nguồn:** Antigravity, nhóm đối chiếu dữ liệu tuần 48 · **Hành động khi trượt:** cách ly

### DQ-R11 · Duy nhất mã chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · toàn bộ bản ghi trong `chuyen_di` |
| Ngưỡng | 0 dòng thừa trùng `chuyen_id` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11 · chạy lúc 06:00 hằng ngày trước bước 1 |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Nhóm Phân tích kinh doanh |
| Phục vụ quyết định | Tránh nhân đôi số chuyến và doanh thu khi JOIN `stg_chuyen_di` với `stg_thanh_toan` |

**Nguồn:** Antigravity, nhóm đối chiếu hợp đồng chuyến đi DAY03 · **Hành động khi trượt:** cách ly

### DQ-R12 · Kịp thời ghi nhận chuyến đi vào kho dữ liệu

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · toàn bộ chuyến đi so với thời điểm kết thúc (hoặc đặt nếu hủy) và `:ngay_trich` |
| Ngưỡng | 0 dòng vào kho trễ hơn 2 giờ hoặc có `ghi_nhan_luc > :ngay_trich` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12 · chạy lúc 06:00 hằng ngày sau ETL |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Steward dữ liệu chuyến đi và Trưởng Data Engineering |
| Phục vụ quyết định | Theo dõi độ trễ nạp dữ liệu để đảm bảo báo cáo sáng không bị thiếu chuyến cuối ngày |

**Nguồn:** Antigravity, nhóm đối chiếu ngưỡng độ trễ profile.py (2 giờ) · **Hành động khi trượt:** cảnh báo

### DQ-R13 · Hợp lệ dấu của giá cước chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · toàn bộ bản ghi có `gia_cuoc_vnd IS NOT NULL` trong `chuyen_di` |
| Ngưỡng | 0 dòng có `gia_cuoc_vnd < 0` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13 · chạy lúc 06:00 hằng ngày trước bước 1 |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Steward dữ liệu chuyến đi và Trưởng khối Tài chính |
| Phục vụ quyết định | Chặn giá cước âm làm giảm sai lệch doanh thu và chỉ số giá trị chuyến |

**Nguồn:** Antigravity, nhóm đối chiếu dữ liệu tuần 48 · **Hành động khi trượt:** chặn

### DQ-R14 · Nhất quán mốc thời gian kết thúc chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · toàn bộ bản ghi có `ket_thuc_luc IS NOT NULL` trong `chuyen_di` |
| Ngưỡng | 0 dòng có thời điểm kết thúc trước thời điểm đặt hoặc sau `:ngay_trich` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R14 · chạy lúc 06:00 hằng ngày sau ETL |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Steward dữ liệu chuyến đi và Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Phát hiện mốc thời gian ngược hoặc ở tương lai làm lệch nhóm ngày doanh thu và đặc trưng thời lượng |

**Nguồn:** Antigravity, nhóm đối chiếu dữ liệu tuần 48 · **Hành động khi trượt:** cảnh báo
