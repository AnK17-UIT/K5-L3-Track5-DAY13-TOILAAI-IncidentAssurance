# Catalog dữ liệu CaseCo

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu ở Lab 3 (Ngày 3), cập nhật suốt khóa.

Catalog trả lời: có dữ liệu gì, ở đâu, của ai, nghĩa là gì. Lineage nằm ở các file `lineage-*.md` cùng thư mục.

Quy tắc, kiểm tra tự động sẽ báo lỗi nếu sai:

- Owner là **một chức danh**, không phải một đơn vị. IT và Data Engineering là custodian, không làm owner.
- Cột “Dữ liệu cá nhân” ghi **Có** hoặc **Không**.
- Mỗi bộ dữ liệu xuất hiện trong một sơ đồ lineage phải có một dòng ở đây.
- Mô tả do AI viết mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]`. Dòng đó chưa được tính là đã có mô tả.

| Bộ dữ liệu | Mô tả | Owner | Steward | Custodian | Dữ liệu cá nhân | CDE | Nguồn tạo ra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| su_kien_ung_dung | Nhật ký sự kiện của ứng dụng đặt xe, mỗi sự kiện một dòng (đặt, nhận, đón, kết thúc, hủy) kèm `chuyen_id` và thời điểm `luc` | Trưởng đội ứng dụng đặt xe | Steward dữ liệu chuyến đi | Trưởng Data Engineering | Không | loai, luc | Ứng dụng đặt xe |
| chuyen_di | Bảng chuyến đi do ứng dụng ghi từ sự kiện, mỗi chuyến một dòng: hành khách, tài xế, kênh, đối tác, trạng thái, giờ đặt, giờ kết thúc, giá cước (đồng) | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering | Có | trang_thai, ket_thuc_luc, kenh, gia_cuoc_vnd | Ứng dụng đặt xe |
| thanh_toan | Giao dịch thanh toán của từng chuyến từ hệ thống thanh toán: số tiền, đơn vị, trạng thái, giờ thanh toán, giờ hoàn tiền | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | so_tien, don_vi, trang_thai | Hệ thống thanh toán |
| stg_chuyen_di | Các chuyến có `trang_thai = 'hoan_thanh'` lấy từ `chuyen_di`, bỏ cột hành khách; chạy mỗi đêm | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering | Có | ket_thuc_luc, kenh, gia_cuoc_vnd | du-lieu/sql/01_stg_chuyen_di.sql |
| stg_thanh_toan | Các thanh toán có `trang_thai = 'thanh_cong'` lấy từ `thanh_toan`, giữ nguyên `so_tien` và `don_vi`; chạy mỗi đêm | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | so_tien, don_vi | du-lieu/sql/02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh | Doanh thu mỗi ngày mỗi kênh: số chuyến đã kết thúc và tổng `so_tien` thanh toán thành công, ngày tính theo `ket_thuc_luc` | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | doanh_thu_vnd, so_chuyen, ngay, kenh | du-lieu/sql/03_doanh_thu_theo_kenh.sql |
| dashboard_doanh_thu | Doanh thu và số chuyến theo tuần (bắt đầu thứ Hai) cho từng kênh, kèm % thay đổi so với tuần trước; làm mới mỗi sáng thứ Hai | Trưởng nhóm Phân tích kinh doanh | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | doanh_thu_vnd, thay_doi_pct | du-lieu/sql/04_dashboard_doanh_thu.sql |
| phan_bo_ngan_sach | Tỷ lệ ngân sách quảng cáo tuần tới của từng kênh, tỷ lệ thuận với doanh thu tuần gần nhất trên dashboard | Trưởng Marketing | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | ty_le_ngan_sach_pct | du-lieu/sql/05_phan_bo_ngan_sach.sql |
| tai_xe_ung_dung | Hồ sơ tài xế do tài xế tự khai và tự sửa trên ứng dụng tài xế; có 5 bản ghi trùng mã đuôi `-B` | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | tai_xe_id, sdt, bien_so | Ứng dụng tài xế |
| tai_xe_ho_so | Hồ sơ tài xế đã được nhóm Quản lý tài xế đối chiếu với giấy tờ: họ tên, biển số đã xác minh | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | ho_ten, bien_so | Nhóm Quản lý tài xế |
| tai_xe_thanh_toan | Thông tin nhận tiền của tài xế trong hệ thống thanh toán: ngân hàng, tài khoản nhận tiền | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | tai_khoan_nhan_tien | Hệ thống thanh toán |

Cột CDE: ghi tên các cột là phần tử dữ liệu trọng yếu (sai thì ảnh hưởng lớn, hoặc vào báo cáo quan trọng), ví dụ `gia_cuoc_vnd`.
