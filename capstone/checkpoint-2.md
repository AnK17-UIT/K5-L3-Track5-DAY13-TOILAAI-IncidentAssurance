# Checkpoint 2 · Khung quản trị AI v1 · Nhóm VinStaff

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Đủ 11 hệ thống A01–A11 (7 hệ thống AI), tách rõ hệ thống AI với quy tắc cứng, mọi hệ thống AI có chủ sở hữu là chức danh nghiệp vụ và cơ chế con người can thiệp. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Cả 7 hệ thống AI có căn cứ phân loại theo EU AI Act và Luật 134/2025/QH15 (cùng QĐ 33/2026), kèm nghĩa vụ ưu tiên và hạn hoàn thành đến 2027-09. |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Đã tích hợp sổ đăng ký và chính sách AI từ Ngày 9 (8 mục cấm CM1–CM8 kiểm được), cập nhật `kiem_dinh_gan_nhat` của A10 thành `2026-12` và đồng bộ SLA giám sát của con người. |
| DPIA (Ngày 6) | capstone/dpia-nhap.md | Đã chép đầy đủ DPIA Ngày 6 (từ fork `K5-L3-Track5-DAY06-BuiDangNhatNguyen-2A202603937-PrivacyLaw`) vào fork Ngày 10 cho tính năng gợi ý điểm đến với 4 luồng dữ liệu, cơ sở pháp lý Điều 9/19 Luật 91/2025, kiểm soát opt-out và kết luận `CHAP_NHAN_CO_DIEU_KIEN`. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Hoàn chỉnh đánh giá tác động AI cho hệ thống rủi ro cao nhất đang chạy (`A08` SafeScore) với 4 tác hại cụ thể, kế thừa DPIA Ngày 6 và đề xuất `CHAP_NHAN_CO_DIEU_KIEN`. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md, ngay-10/lab-10-phan-b/tra-loi.md | Hoàn tất kiểm định công bằng `v1` (`0.708`, DI khu vực `0.47`) và `v2` (`0.693`, DI 3 chiều đạt `0.95–0.99` sau `BO_BIEN;TRONG_SO`), giải thích `H00915`, đề xuất `TRA_LAI` với 5 điều kiện và hoàn thành đủ 7 mục Phần B khớp 7 tệp JSON trong `ket-qua/`. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đã hoàn thiện đủ 10 mục theo Mitchell và cs. (2019), khớp toàn bộ số liệu bảng mục 7 với `ket-qua/v2-cong-bang.md` (ghi rõ nhóm nhỏ `n = 40`), giữ đúng chủ hệ thống `Trưởng phòng Tuyển dụng tài xế` và kèm bản tóm tắt lời thường cho ứng viên. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Giám đốc Vận hành tài xế (file đánh giá `A08` SafeScore; `A10` giữ nhất quán Trưởng phòng Tuyển dụng tài xế) | Trưởng phòng Tuyển dụng tài xế | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | Tác động CAO | EU `CAO` (Phụ lục III 4a), VN `THAP` | EU `CAO`, VN `THAP`, nội bộ `CAP_3` (`R3a;R3b;R2a`) | Mục 1 nhắc `A10` thuộc `CAP_3`, trạng thái `CHO_PHE_DUYET` | Hệ thống rủi ro cao (Phụ lục III 4a), `CAP_3` | CO |
| Tác hại hay chỉ số công bằng chính | Tuyển dụng tài xế (`HO_TRO`, nhân viên quyết định cuối) | Nghĩa vụ `EU-RM;EU-DG;EU-HO;EU-CA;EU-AR` | Bắt buộc kiểm định công bằng (`EV-CB`) cho quyết định về người | Kiểm soát bất công và quyền khiếu nại cho hệ thống `CAP_3` | `DI >= 0.80` (v2 đạt giới `0.95`, tuổi `0.99`, khu vực `0.99`; theo dõi `EO`, `PP`) khớp `ket-qua/v2-cong-bang.md` | CO |

## Điểm yếu nhất nhóm tự thấy

Điểm yếu lớn nhất hiện tại của Khung quản trị AI v1 nằm ở hai khoảng trống chính: (1) Về dữ liệu và thống kê của DriverFast (`A10`), nhãn `ket_qua` là quyết định lịch sử của nhân viên chứ chưa phải hiệu suất an toàn lái xe thực tế; sau giảm thiểu `v2`, dù `DI` đạt `0.95–0.99`, nhóm từ `50` tuổi trở lên chỉ có `40` hồ sơ (`n < 50`, chênh `EO = 0.15`), ô giao thoa `Nữ × NOI_THANH` (`n = 55`) chỉ đạt impact ratio `0.75` (KTC 95% `[0.52, 1.08]`), chênh `PP` khu vực tăng lên `0.21` và kiểm định thiếu nhân khẩu học cho thấy cận DI dao động `[0.86, 0.99]`; (2) Về quản trị tổng thể, ba hệ thống `CAP_3` đang chạy (`A05`, `A08`, `A11`) vẫn ở trạng thái `CHUA` kiểm định độc lập (đã ghi kế hoạch và hạn kiểm định bù trước `2027-09` trong Charter), và chủ sở hữu `A05` trong `so-dang-ky-ai.csv` đã chuyển về `Giám đốc Vận hành` để tách Tuyến 1 khỏi Tuyến 2 (cần đồng bộ lại file tham khảo `danh-muc-ai.csv` và `xep-loai-rui-ro.csv` ở kỳ rà soát tiếp theo).
