# Data contract · Bảng dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào `capstone/quyet-dinh/`.

**Bên tạo (owner):** Trưởng khối Vận hành
**Custodian:** Data Engineering
**Phiên bản:** 1.0.0
**Ngày hiệu lực:** 2026-12-02

## Schema và ý nghĩa

| Trường | Kiểu | Bắt buộc | Ý nghĩa |
| --- | --- | --- | --- |
| chuyen_id | văn bản | Có | Mã chuyến, duy nhất |
| hanh_khach_id | văn bản | Có | Mã hành khách |
| tai_xe_id | văn bản | Không | Mã tài xế; trống nếu hủy trước khi có tài xế nhận |
| kenh | văn bản | Có | ung_dung, doi_tac hoặc doanh_nghiep |
| doi_tac_id | văn bản | Không | Mã đối tác khi kenh là doi_tac |
| trang_thai | văn bản | Có | hoan_thanh hoặc huy |
| dat_luc | thời điểm | Có | Lúc khách đặt, giờ Việt Nam |
| ket_thuc_luc | thời điểm | Không | Lúc tài xế bấm kết thúc chuyến |
| gia_cuoc_vnd | số nguyên | Không | Giá cước chuyến đi tính bằng đồng Việt Nam (VNĐ), đã bao gồm cước quãng đường và phụ phí cao điểm theo biểu giá CaseCo; chưa bao gồm tiền tip và khoản khuyến mãi riêng của đối tác; chỉ phát sinh khi trang_thai là hoan_thanh |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng |
| --- | --- | --- |
| Định danh chuyến duy nhất (chuyen_id không trùng, không NULL) | 100% duy nhất (0% trùng lặp và 0% NULL) | Truy vấn SQL hằng đêm trước 01_stg_chuyen_di.sql: COUNT(*) = COUNT(DISTINCT chuyen_id) và COUNT(chuyen_id IS NULL) = 0 |
| Đầy đủ và hợp lệ kênh đặt xe, trạng thái chuyến (kenh, trang_thai) | 0% bản ghi NULL hoặc ngoài danh mục hợp lệ | Truy vấn SQL hằng đêm kiểm tra kenh IN ('ung_dung','doi_tac','doanh_nghiep') và trang_thai IN ('hoan_thanh','huy') |
| Đầy đủ giá cước cho chuyến hoàn thành (gia_cuoc_vnd) | >= 99,5% bản ghi có trang_thai = 'hoan_thanh' có gia_cuoc_vnd không NULL | Truy vấn SQL hằng đêm trên bảng chuyen_di sau mỗi lượt nạp |
| Miền giá trị và đơn vị tiền hợp lệ của gia_cuoc_vnd (VNĐ) | >= 99,9% chuyến hoàn thành có gia_cuoc_vnd từ 10.000 đến 5.000.000 VNĐ | Kiểm tra phân phối giá trị hằng đêm nhằm phát hiện sớm lỗi đổi đơn vị tiền tệ |
| Hợp lệ mốc thời gian và độ trễ nạp dữ liệu (dat_luc, ket_thuc_luc) | 100% chuyến hoàn thành có ket_thuc_luc >= dat_luc; 100% dữ liệu ngày T sẵn sàng trước 01:00 ngày T+1 (trễ <= 60 phút) | Truy vấn SQL hằng đêm (ket_thuc_luc < dat_luc = 0) và log hoàn tất job ETL trước 01:00 giờ Việt Nam |

## Thay đổi

**Báo trước (ngày):** 14 ngày
**Báo qua:** Kênh #data-contracts và email thông báo tới danh sách bên dùng
**Ai duyệt thay đổi:** Trưởng khối Vận hành

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Đối soát chuyến hoàn thành với bảng thanh_toan, tính doanh thu theo kênh và lập báo cáo tài chính | Trưởng khối Tài chính |
| Khối Vận hành | Theo dõi sản lượng chuyến hoàn thành, tỷ lệ hủy chuyến và điều phối năng lực tài xế | Steward dữ liệu chuyến đi |
| Marketing | Đánh giá hiệu quả tăng trưởng theo kênh (ung_dung, doi_tac, doanh_nghiep) và phân bổ ngân sách tuần | Trưởng Marketing |
| Nhóm Phân tích kinh doanh | Tạo bảng doanh_thu_theo_kenh, làm mới dashboard_doanh_thu sáng thứ Hai và phân tích biến động tuần | Trưởng nhóm Phân tích kinh doanh |
