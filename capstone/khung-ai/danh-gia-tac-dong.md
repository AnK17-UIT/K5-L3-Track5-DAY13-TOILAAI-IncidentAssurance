# Đánh giá tác động · A08 Điểm an toàn lái xe (SafeScore) · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: Chấm điểm hành vi lái xe an toàn (SafeScore, `A08`) từ dữ liệu phanh gấp, tăng tốc và tốc độ thu qua cảm biến trên ứng dụng tài xế để xếp hạng an toàn, làm căn cứ xét thưởng và kỷ luật tài xế (`HO_TRO`). Trong 4 hệ thống `CAP_3` ở sổ đăng ký AI (`A05`, `A08`, `A10`, `A11`), `A08` được chọn làm hệ thống rủi ro cao nhất cần ưu tiên đánh giá vì thuộc bậc EU `CAO` (Phụ lục III điểm 4(b)), đang chạy production trên diện rộng (`DANG_CHAY`) nhưng chưa qua kiểm định độc lập (`CHUA`), tác động trực tiếp đến thu nhập và kỷ luật lao động (trong khi `A10` đang chờ phê duyệt và đã xét ở Chu trình 3, còn `A11` là xác minh 1:1 bậc EU tối thiểu).
- Ai dùng kết quả, có người duyệt trước không: Trưởng nhóm Vận hành tài xế sử dụng kết quả xếp hạng để xét thưởng định kỳ và đề xuất/áp dụng hình thức kỷ luật; Chủ hệ thống là Giám đốc Vận hành tài xế (`UB_AI;DPO` phê duyệt theo `CAP_3`, quy tắc `R3a;R3b;R2a`).
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Toàn bộ đội ngũ tài xế đang hoạt động trên nền tảng CaseCo tại Việt Nam (khoảng 42.000 tài xế) và thị trường mở rộng nếu áp dụng; gián tiếp ảnh hưởng hành khách và an toàn giao thông công cộng.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Dùng lại luồng thu thập dữ liệu cảm biến phanh gấp, tăng tốc, tốc độ và định vị gắn với mã tài xế; cơ sở pháp lý thực hiện hợp đồng hợp tác và quy định an toàn vận hành theo Điều 9, Điều 19 Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và GDPR; phân quyền truy cập, mã hóa truyền tải/lưu trữ, cơ chế opt-out/quyền yêu cầu tiếp cận dữ liệu của tài xế.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: Sai số đo lường của cảm biến thiết bị dẫn tới chấm điểm oan và cắt thưởng/kỷ luật sai; thiên lệch hệ thống theo điều kiện giao thông, mật độ nội đô hay khung giờ cao điểm; nguy cơ Trưởng nhóm Vận hành tài xế "đóng dấu tự động" theo điểm số mà không kiểm chứng hoàn cảnh thực tế; và tác động sinh kế không thể đảo ngược nếu tài xế bị khóa tài khoản hoặc mất thu nhập kéo dài.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| Cảm biến điện thoại hoặc GPS ghi nhận sai, hoặc phanh gấp tránh tai nạn bị tính là lái ẩu dẫn tới cắt thưởng, kỷ luật oan | Tài xế dùng thiết bị cấu hình thấp, chạy tuyến đường xấu hoặc xử lý tình huống khẩn cấp | 3 | 3 | MOT_PHAN |
| Thiên lệch điểm số theo hạ tầng giao thông nội đô đông đúc và giờ cao điểm khiến tài xế chạy ca cao điểm bị xếp hạng thấp kéo dài | Nhóm tài xế hoạt động tại khu vực ùn tắc hoặc ca giờ cao điểm | 3 | 2 | MOT_PHAN |
| Thiếu minh bạch lý do trừ điểm và hiện tượng Trưởng nhóm Vận hành tài xế duyệt kỷ luật theo điểm máy mà không xác minh | Tài xế bị xếp hạng thấp hoặc đứng trước quyết định đình chỉ, chấm dứt hợp tác | 3 | 2 | KHONG |
| Dữ liệu giám sát tốc độ và hành vi lái xe bị lạm dụng mở rộng mục đích sang đánh giá hoặc trừng phạt ngoài phạm vi an toàn ban đầu | Toàn bộ đội ngũ tài xế hoạt động trên nền tảng CaseCo | 2 | 2 | MOT_PHAN |

## 4. Quyền và lợi ích bị chạm tới

- Quyền hưởng thu nhập, tiền thưởng hợp pháp và đánh giá kỷ luật công bằng, có căn cứ xác thực.
- An toàn giao thông và an toàn tính mạng thực chất (không tạo động cơ ngược khiến tài xế ngần ngại phanh tránh va chạm vì sợ tụt điểm SafeScore).
- Quyền được giải thích rõ sự kiện làm giảm điểm, quyền được con người có đủ thông tin xem xét lại và quyền khiếu nại độc lập theo nghĩa vụ `EU-HO` và `EU-D-WORK`.
- Quyền riêng tư và giới hạn mục đích đối với dữ liệu hành vi, vị trí di chuyển liên tục của tài xế.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| Cảm biến ghi nhận sai hoặc phanh gấp tránh tai nạn bị tính là lái ẩu gây phạt oan | Hiệu chỉnh ngưỡng cảm biến theo từng nhóm thiết bị, đối chiếu bối cảnh giao thông trước khi kết luận vi phạm và yêu cầu Nhóm Kiểm định mô hình độc lập kiểm định tỷ lệ dương tính giả (`EV-KD`) | Giám đốc Vận hành tài xế |
| Thiên lệch điểm số giữa khu vực nội đô/giờ cao điểm và ngoại ô | Chuẩn hóa điểm SafeScore theo phân nhóm khu vực, khung giờ và mật độ giao thông; thực hiện kiểm định công bằng (`EV-CB`) theo khu vực và loại xe định kỳ 6 tháng | Phòng Rủi ro AI |
| Thiếu minh bạch và duyệt kỷ luật theo điểm máy không qua xác minh thực tế | Bắt buộc Trưởng nhóm Vận hành tài xế kiểm tra bằng chứng sự kiện chi tiết trước mọi quyết định kỷ luật/cắt thưởng, bảo đảm người có thẩm quyền xem xét lại quyết định ảnh hưởng thu nhập/khóa tài khoản trong 24 giờ (khớp Mục 2 Chính sách AI), theo dõi tỷ lệ đảo ngược quyết định và mở kênh khiếu nại phản hồi chính thức trong 48 giờ (`EV-CN`) | Giám đốc Vận hành tài xế |
| Lạm dụng dữ liệu giám sát hành vi vượt mục đích an toàn ban đầu | Khóa chặt giới hạn mục đích trong chính sách dữ liệu và DPIA; công bố minh bạch tiêu chí SafeScore cho tài xế; cập nhật `EV-DPIA` và ý kiến Pháp chế (`EV-PC`) đáp ứng nghĩa vụ `EU-D-WORK` và `EU-HO` | Cán bộ bảo vệ dữ liệu cá nhân (DPO) |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Mức trung bình; vẫn tồn tại nguy cơ nhiễu cảm biến hoặc biến động thời tiết/mùa vụ làm lệch phân phối điểm nên cần giám sát định kỳ tỷ lệ khiếu nại thành công và độ lệch điểm theo khu vực hằng tháng.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: Vì `A08` đang chạy production nhưng chưa có kiểm định độc lập (`CHUA`), hệ thống chỉ được tiếp tục vận hành nếu trong vòng 60 ngày hoàn tất kiểm định độc lập (`EV-KD`), kiểm định công bằng (`EV-CB`), cập nhật quy trình giám sát của con người (`EV-CN`), kế hoạch giám sát sau triển khai (`EV-GS`), cập nhật `EV-DPIA` và trình Ủy ban Quản trị AI (`UB_AI`) cùng `DPO` tái phê duyệt trước hạn `2027-09`; tạm dừng áp dụng hình thức đình chỉ hoặc khóa tài khoản chỉ dựa trên SafeScore cho tới khi có kết quả kiểm định độc lập đạt yêu cầu.
