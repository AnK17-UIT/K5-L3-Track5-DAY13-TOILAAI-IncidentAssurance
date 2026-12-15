# Lineage cấp cột · pipeline doanh thu và đặc trưng tài xế

Bản nháp do Codex tạo theo SQL gốc, chờ AnK17-UIT review. Nguồn bằng chứng là bốn file trong du-lieu/sql/ và tên cột từ lệnh python3 scripts/chay_pipeline.py đã chạy thành công.

## Các cạnh theo từng bước SQL

DIRECT mô tả giá trị được chép, biến đổi hoặc tổng hợp. INDIRECT mô tả phụ thuộc do lọc, ghép, nhóm và điều kiện. Bảng ghi cạnh từng bước để lần theo đường đi qua staging.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.tai_xe_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.doi_tac_id | chuyen_di.doi_tac_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.doi_tac_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.dat_luc | chuyen_di.dat_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.dat_luc | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_thanh_toan.thanh_toan_id | thanh_toan.thanh_toan_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.thanh_toan_id | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.thoi_diem | thanh_toan.thoi_diem | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.thoi_diem | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.ngay | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |

COUNT(*) phụ thuộc số dòng sau JOIN hoặc FILTER. Bảng thể hiện các phụ thuộc này bằng cạnh INDIRECT. Không gán COUNT(*) cho một cột giá trị tùy ý. Ở bước 3, một chuyến ghép nhiều thanh toán làm tăng số dòng được COUNT và cần được kiểm tra theo quan hệ nghiệp vụ đã duyệt.

## Phân tích tác động

**Thay đổi:** đã xác minh dữ liệu tuần 48 có 15 dòng thanh toán don_vi=nghin_VND, đồng thời báo cáo cộng trực tiếp so_tien cùng các dòng VND. Cơ chế ảnh hưởng được đo trên SQL gốc trong SQLite in-memory, chi tiết tại [DQ-1](https://github.com/AnK17-UIT/K5-L3-Track5-Day04-NhomDA-DataQuality/blob/6bc0109f7c05b4b184216f105c4303b83fab3939/ngay-04/nhat-ky-su-co.md). Chưa có log để xác nhận lịch sử thay đổi đơn vị tại hệ thống nguồn.

**Cột hạ nguồn bị ảnh hưởng:** đi theo thanh_toan.so_tien → stg_thanh_toan.so_tien → doanh_thu_theo_kenh.doanh_thu_vnd. Bước 2 giữ nguyên số tiền và đơn vị. Bước 3 SUM trực tiếp số tiền, không chuyển đổi đơn vị, nên phần tiền đổi sang nghìn đồng sẽ bị cộng theo giá trị số nhỏ hơn 1.000 lần nếu vẫn là cùng khoản thanh toán.

**Báo cho:** Giám đốc Kinh doanh đang dùng dashboard theo mô tả bước 3, bên cung cấp thanh toán, Trưởng khối Tài chính là owner CDE thanh toán và Steward dữ liệu doanh thu theo owners.md đã xác nhận. Data Engineering nhận yêu cầu khoanh vùng kỹ thuật.

**Chặn, cảnh báo hay cách ly:** được đề xuất là cách ly phần chưa xác định đơn vị, giữ bản báo cáo gần nhất đã kiểm chứng. Nếu chưa phân biệt được phạm vi sai, đề xuất chặn phát hành báo cáo doanh thu mới để owner quyết định. Trưởng khối Tài chính quyết định chặn nguồn thanh_toan, Chủ tịch Hội đồng dữ liệu ký duyệt thay đổi đơn vị tiền hoặc ảnh hưởng liên khối. Mã luật và mức sự cố chờ đồng bộ với thành viên 2. SLA khoanh vùng theo mức đã chốt là 2/8/24 giờ.

**Vì sao:** lỗi này giữ nguyên kiểu số nguyên, đi qua staging rồi vào tổng tiền phục vụ quyết định tài chính. Bước 4 đọc chuyen_di trực tiếp nên thay đổi chỉ ở thanh_toan.so_tien không truyền vào đặc trưng tài xế qua pipeline hiện tại.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** đối chiếu CSV cho thấy CX48104 có gia_cuoc_vnd=-103000, CX48241 có gia_cuoc_vnd=-145000, cả hai trang_thai=hoan_thanh. Bước 4 đưa giá âm vào AVG nên làm giảm gia_tb_vnd của TX0010 và TX0020 so với kịch bản loại bỏ hai giá trị âm để đối soát. Đây là chiều tác động toán học, giá đúng vẫn cần chứng từ. Nguồn còn có 3 dòng trang_thai=hoan thanh trong khi CASE dùng hoan_thanh, nên các dòng đó bị loại khỏi tập giá tính AVG dù vẫn được COUNT vào so_chuyen_dat. Cần xác nhận trạng thái gốc trước khi quy đổi tên. Cơ chế rủi ro từ SQL đã xác định được như sau. Sai gia_cuoc_vnd ở chuyến hoàn thành làm lệch gia_tb_vnd theo hướng giá sai. Sai trang_thai làm thay đổi nhánh CASE của ty_le_huy và tập chuyến tham gia gia_tb_vnd. Nếu trạng thái hủy bị ghi thành một giá trị khác, đóng góp vào tỷ lệ hủy chuyển từ 1 sang 0 nên tỷ lệ bị giảm. tai_xe_id bị thiếu làm dòng bị lọc trước khi tính đặc trưng. Sai ket_thuc_luc có thể làm sai chuyen_cuoi_luc. Các trường hợp cụ thể ở trên được quan sát trực tiếp trên CSV, chưa tính là bằng chứng chạy skill profile.

**Lệch giữa lúc huấn luyện và lúc chạy:** có thể xảy ra khi dữ liệu huấn luyện được chuẩn hóa ở staging, còn bước 4 tính đặc trưng từ bảng gốc. Cần áp dụng cùng quy ước trạng thái, đơn vị và xử lý thiếu trong cả hai luồng, rồi so sánh phiên bản biến đổi cùng kỳ dữ liệu.

**Quy tắc nào của nhóm nên chạy trước bước 4:** cần phủ tính đầy đủ và định dạng tai_xe_id, miền trang_thai, đơn vị và tính hợp lệ gia_cuoc_vnd, thứ tự thời gian, tính duy nhất của chuyen_id. Danh sách mã DQ-R cụ thể chờ bộ thẻ và SQL của thành viên 2. Chạy trên bảng chuyen_di gốc trước bước 4 vì kiểm tra riêng staging không phủ đường đọc này.
