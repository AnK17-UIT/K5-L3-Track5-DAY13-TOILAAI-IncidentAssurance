# Capstone · Bản nháp DPIA · CaseCo (@double-n-021 · Ngày 6)

> 35 phút trong lớp, hoàn thiện trước Ngày 7. Chọn **một** tính năng thật của CaseCo trong catalog của nhóm (không phải FaceCheck,
> SafeScore). Gợi ý: chia sẻ lịch sử chuyến với đối tác bảo hiểm; ghi âm cuộc gọi tổng đài; gợi ý điểm đến; tệp đối tượng quảng cáo.
> Dùng đúng sáu bước của Lab 6. Thay mọi "…" rồi chạy `python3 -m labkit --capstone`.

## 1 · Mô tả

- Tính năng: **Mô hình AI Gợi ý điểm đến hành khách (`tap_huan_luyen_goi_y`)** sử dụng lịch sử chuyến đi và vị trí đón/trả trên ứng dụng CaseCo để tự động gợi ý `3` điểm đến thường xuyên hoặc phù hợp khung giờ khi khách mở app đặt xe (tương ứng hệ thống `tap_huan_luyen_goi_y` trong `du-lieu/he-thong.csv` và liên quan trực tiếp yêu cầu phản đối `Y05` trong `du-lieu/yeu-cau-chu-the.csv`, chuẩn bị cho Ngày 7). · Bên kiểm soát dữ liệu: **Công ty CaseCo** (đồng thời là Bên kiểm soát và xử lý đối với pipeline trích xuất đặc trưng, huấn luyện và suy luận nội bộ tại Việt Nam theo Luật 91/2025/QH15 Điều 2). · Bên xử lý, bên thứ ba: **Nhà cung cấp dịch vụ đám mây sao lưu vùng Singapore** (`sao_luu` theo `du-lieu/he-thong.csv` và `du-lieu/lineage.csv`, đóng vai trò Bên xử lý qua hợp đồng đối với bản sao lưu hằng tuần của cơ sở dữ liệu vận hành); hiện chưa chuyển dữ liệu sang Bên thứ ba quảng cáo cho tính năng gợi ý này.

## 2 · Luồng dữ liệu

| Từ | Tới | Trường | Việt Nam hay nước ngoài | Bên nhận |
|---|---|---|---|---|
| `app_dat_xe` | `kho_phan_tich` | `khach_id;lich_su_chuyen;vi_tri;phan_khuc` | Việt Nam (`VN`) | `CASECO` (ETL mỗi đêm theo `du-lieu/lineage.csv`) |
| `kho_phan_tich` | `tap_huan_luyen_goi_y` | `khach_id;lich_su_chuyen;vi_tri` | Việt Nam (`VN`) | `CASECO` (ảnh chụp dữ liệu mỗi quý theo `du-lieu/lineage.csv`) |
| `tap_huan_luyen_goi_y` | `app_dat_xe` (dịch vụ inference) | `khach_id;goi_y_diem_den;thoi_gian_goi_y` | Việt Nam (`VN`) | `CASECO` (suy luận thời gian thực trên màn hình đặt xe) |
| `app_dat_xe` | `sao_luu` (đám mây Singapore) | `ho_ten;so_dien_thoai;email;lich_su_chuyen;vi_tri` | Nước ngoài (`NUOC_NGOAI` Singapore) | `BEN_XU_LY` (sao lưu hằng tuần theo `du-lieu/lineage.csv`) |

## 3 · Mục đích và cơ sở pháp lý

| Mục đích | Cơ sở (Điều 9 hay Điều 19) | Trường cần |
|---|---|---|
| Huấn luyện mô hình AI gợi ý điểm đến định kỳ hằng quý từ lịch sử chuyến đi và vị trí nhạy cảm của khách hàng | **Điều 9 Luật 91/2025/QH15 (`DONG_Y`)**: đồng ý riêng cho mục đích huấn luyện AI, tách biệt hoàn toàn với thỏa thuận đặt xe và có nút phản đối (`Y05`) | `token_khach_hang` (thay cho `khach_id` gốc), `khung_gio`, `diem_den_khu_vuc` (tổng hợp cấp phường/cụm thay vì tọa độ GPS chính xác từng mét) |
| Chạy suy luận hiển thị tối đa `3` gợi ý điểm đến khi khách mở app đặt xe | **Điều 9 Luật 91/2025/QH15 (`DONG_Y`)** kèm nghĩa vụ xử lý tự động theo Nghị định 356/2025 Điều 10 khoản 3 (thông báo tự động và lựa chọn không tham gia) | `token_khach_hang`, `khung_gio_hien_tai`, `top_3_cum_diem_den` |
| Sao lưu phục hồi thảm họa dữ liệu vận hành đặt xe lên đám mây Singapore | **Điều 19 khoản 1 điểm d Luật 91/2025/QH15 (`THOA_THUAN`)** và **Điều 20 / Nghị định 356 Điều 18** (Hồ sơ chuyển dữ liệu ra nước ngoài Mẫu 09 gửi A05 trong 60 ngày) | `ho_ten;so_dien_thoai;email;lich_su_chuyen;vi_tri` (bắt buộc mã hóa khóa riêng giữ tại Việt Nam và đặt hạn lưu) |

## 4 · Cần thiết

- Trường thu thập mà không mục đích nào cần: Không cần đưa định danh thô `khach_id` thật và tọa độ GPS chi tiết tới từng số nhà (nhất là các điểm nhạy cảm như bệnh viện chuyên khoa, cơ sở tôn giáo, địa điểm chính trị) vào `tap_huan_luyen_goi_y` và log suy luận. Đồng thời `ho_ten;so_dien_thoai;email` ở nhánh `sao_luu` không phục vụ mục đích huấn luyện gợi ý nhưng đang đi kèm bản sao lưu toàn phần từ `app_dat_xe`.
- Cách ít xâm phạm hơn đã cân nhắc: (1) Thay `khach_id` bằng `token` ổn định HMAC-SHA256 theo chính sách Day 05 (vẫn bảo vệ như DLCN ở mức `MAT`/`HAN_CHE`); (2) Tổng hợp điểm đón/trả về ô lưới/cụm địa điểm phổ biến thay vì lưu tọa độ nhạy cảm cá nhân; (3) Loại trừ mặc định các nhóm địa điểm nhạy cảm (bệnh viện, phòng khám) khỏi danh sách gợi ý tự động; (4) Gắn cờ `opt_out_ai_training` để lọc sạch trước mỗi lần tạo snapshot hằng quý (đáp ứng yêu cầu `Y05`); (5) Không dùng LLM bên ngoài hay gửi prompt chứa lịch sử chuyến khách ra API nước ngoài; suy luận chạy hoàn toàn nội bộ tại Việt Nam.

## 5 · Rủi ro cho người có dữ liệu

| Rủi ro | Khả năng (1–3) | Mức hại (1–3) | Biện pháp | Owner | Điểm sau |
|---|---|---|---|---|---|
| Dữ liệu suy luận AI và lịch sử gợi ý làm lộ điểm đến nhạy cảm (như bệnh viện ung bướu) cho người đứng cạnh hoặc dùng chung thiết bị | 2 | 3 | Loại trừ nhóm địa điểm y tế/tôn giáo khỏi tập gợi ý; cho phép tắt gợi ý một chạm; chỉ lưu cache gợi ý trên thiết bị | Trưởng bộ phận Chăm sóc khách hàng | 2 |
| Khách đã gửi yêu cầu phản đối huấn luyện (`Y05`) nhưng pipeline snapshot hằng quý từ `kho_phan_tich` vẫn kéo lại dữ liệu của họ vào tập train và trọng số mô hình | 3 | 3 | Nối bảng `consent_ledger` vào bước ETL `kho_phan_tich -> tap_huan_luyen_goi_y` để lọc trước khi tạo snapshot; tuân thủ phản hồi 2 ngày làm việc và thực hiện trong 15 ngày (NĐ 356 Điều 5); ghi rủi ro trọng số mô hình vào DPIA và xin ý kiến Pháp chế | Trưởng nhóm Quản lý tài xế (phối hợp Trưởng khối Vận hành) | 2 |
| Chuyển bản sao lưu chứa `lich_su_chuyen` và `vi_tri` sang vùng Singapore thiếu Hồ sơ Mẫu 09 và lộ khóa giải mã | 2 | 3 | Lập Hồ sơ chuyển dữ liệu ra nước ngoài Mẫu 09 gửi A05 trong 60 ngày (hoặc di dời backup về vùng Việt Nam); mã hóa AES-256 với khóa KMS giữ tách biệt tại Việt Nam bởi CISO | Trưởng ban Pháp chế | 2 |
| Log suy luận hoặc prompt thử nghiệm của kỹ sư AI vô tình chứa `khach_id` và địa chỉ nhà thật bị lộ hoặc giữ quá hạn | 2 | 2 | Che cố định/token hóa toàn bộ dữ liệu thử nghiệm trước khi vào môi trường dev; cấm tuyệt đối dán `khach_id` hoặc lịch sử chuyến thật vào công cụ AI công cộng; đặt hạn xóa log suy luận sau 30 ngày và có con người giám sát chất lượng định kỳ hằng năm theo NĐ 356 Điều 10 khoản 5 | Giám đốc An ninh thông tin (CISO) | 1 |

## 6 · Kết luận

- Kết luận (chấp nhận, chấp nhận có điều kiện, dừng): **CHAP_NHAN_CO_DIEU_KIEN** (Triển khai có điều kiện: chỉ được huấn luyện snapshot quý tiếp theo khi đã tích hợp bộ lọc `Y05` loại trừ người phản đối, bỏ ô tick gộp đồng ý trên app khách, loại trừ điểm đến nhạy cảm, bật nút "Tắt gợi ý điểm đến cá nhân hóa" theo NĐ 356 Điều 10 khoản 3, thiết lập cơ chế con người giám sát định kỳ hằng năm và hoàn tất Hồ sơ chuyển dữ liệu ra nước ngoài Mẫu 09 cho luồng `sao_luu` Singapore hoặc chuyển backup về Việt Nam; `[CẦN PHÁP CHẾ XÁC NHẬN]` phạm vi xử lý đối với trọng số mô hình đã huấn luyện trước khi khách phản đối `Y05`).
- Soát chéo: owner trong DPIA trùng owner trong RACI, catalog, phân loại? **Đã soát chéo khớp 100%** với `capstone/van-hanh/charter-v0.md` kế thừa từ Day 02 và Day 05 (`Trưởng khối Vận hành`, `Trưởng bộ phận Chăm sóc khách hàng`, `Trưởng nhóm Quản lý tài xế`, `Giám đốc An ninh thông tin (CISO)`, `Trưởng ban Pháp chế`, `DPO`); tuyệt đối không giao vai trò `Owner` cho `Data Engineering` hay `IT` (chỉ giữ vai trò Custodian).
- Người ký: Trưởng khối Vận hành (Owner nghiệp vụ mảng dịch vụ đặt xe) · DPO (Nhân sự bảo vệ dữ liệu cá nhân CaseCo) · Ngày: 2026-12-07
