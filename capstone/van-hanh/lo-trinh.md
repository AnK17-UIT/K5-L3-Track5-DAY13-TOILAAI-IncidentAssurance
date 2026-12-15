# Lộ trình 12 tháng · bản nhóm TOILAAI

> Bảng việc theo quý ở [capstone/van-hanh/lo-trinh.csv](./lo-trinh.csv). Mức trưởng thành theo thang 1 tới 5 của Ngày 2.
> Lưu ý minh bạch ngân sách: Mọi con số chi phí trong lộ trình là **ước tính giả định nội bộ** phục vụ xin chủ trương đầu tư, **chưa phải ngân sách đã được Hội đồng quản trị phê duyệt**.

- Mức trưởng thành hiện tại (1 tới 5): 2
- Mức mục tiêu sau 12 tháng: 3
- Bằng chứng cho mức hiện tại: CaseCo đã hình thành bộ khung nền tảng qua Ngày 2–12 gồm: RACI 1 chữ `A` nghiệp vụ (`charter-v0.md`), baseline `100%` (11/11 bảng dữ liệu lõi ngày `2026-12-02`) trên catalog, lịch lưu giữ/RBAC-ABAC, DPIA hoàn chỉnh cho FaceCheck/SafeScore (`DUNG`) và nháp DPIA gợi ý điểm đến, danh mục & sổ đăng ký `7` hệ thống AI (`4` CAP_3, `2` CAP_2, `1` CAP_1), kiểm định công bằng lần đầu cho `A10` DriverFast (`12/2026`) và chính sách AI tạo sinh với 5 rào chắn. Tuy nhiên mức trưởng thành hiện chỉ dừng ở **Mức 2 (Lặp lại được ở từng mảng, chưa đồng bộ vận hành kiểm chứng)** do 4 khoảng trống thực tế: (1) `3/4` hệ thống AI cấp 3 đang chạy thật (`A05`, `A08`, `A11`) vẫn ở trạng thái chưa qua kiểm định độc lập; (2) hợp đồng mẫu với nhà cung cấp AI (`NovaLM`) chưa có các điều khoản bắt buộc về cấm huấn luyện, mốc báo sự cố theo giờ, nơi lưu dữ liệu, quyền kiểm toán và rút lui; (3) còn mâu thuẫn giữa các ngày về chủ sở hữu `A05` và mốc SLA khoanh vùng sự cố; và (4) chưa có cổng kiểm thử hồi quy tự động chặn đổi cấu hình trên CI/CD hay cơ chế niêm phong nhật ký có nhân chứng độc lập.
- Ba việc nhóm chủ động KHÔNG làm trong 12 tháng này, và vì sao: (1) **Không chạy đua lấy chứng nhận ISO/IEC 42001 toàn doanh nghiệp ngay trong năm 1**, vì tập trung trả nợ kiểm định độc lập cho `3` hệ thống `CAP_3` đang chạy (`A05`, `A08`, `A11`), vá phụ lục hợp đồng NCC và thiết lập quy trình sự cố 30 phút / 72 giờ giúp giảm tác hại pháp lý và vận hành thực tế cho ~42.000 tài xế và khách hàng nhanh hơn nhiều so với chứng nhận hình thức; (2) **Không tự xây dựng hoặc huấn luyện mô hình ngôn ngữ lớn (LLM) riêng từ đầu để thay thế ngay NCC**, vì đòi hỏi hạ tầng GPU, dữ liệu sạch và năng lực an toàn quá lớn trong khi áp dụng rào chắn truy xuất (`truy_xuat_theo_quyen`), che PII theo phiên và phụ lục `KHONG_HUAN_LUYEN` giúp kiểm soát rủi ro ngay ở năm 1; (3) **Không tự động hóa hoàn toàn quyết định kỷ luật tài xế hoặc tạm giữ tiền cuốc bỏ qua người duyệt (`A05`, `A08`, `A10`)**, vì rủi ro sai số cảm biến và thiên lệch dữ liệu lịch sử vẫn bắt buộc giữ lớp bảo vệ con người trong vòng (`TRONG_VONG`).

## Năm ưu tiên trong 12 tháng đầu (gắn với lỗ hổng thật của CaseCo)

1. **Ưu tiên 1 (Q1) · Vá khẩn lỗ hổng sự cố và hợp đồng bên thứ ba (NovaLM):** Ban hành Sổ tay sự cố `30 phút / 72 giờ` + diễn tập khoanh vùng cho Trợ lý CaseCo (`A06`), đồng thời đàm phán phụ lục bổ sung `7` điều khoản bắt buộc (`KHONG_HUAN_LUYEN` thay cho cụm "cải thiện dịch vụ", `BAO_SU_CO` có mốc giờ `<= 24 giờ`, `NOI_LUU_DU_LIEU`, `QUYEN_KIEM_TOAN`, `NHA_THAU_PHU`, `BAO_TRUOC_DOI_MO_HINH` `>= 30 ngày`, và `RUT_LUI`).
2. **Ưu tiên 2 (Q1–Q3) · Đóng khoản nợ kiểm định 3 hệ thống `CAP_3` đang chạy (`A08`, `A05`, `A11`) & cơ chế dừng `A10`:** Giải quyết dứt điểm trạng thái chưa kiểm định độc lập trong sổ đăng ký trước hạn `2027-09` (ưu tiên `A08` SafeScore trong 60 ngày vì ảnh hưởng ~42.000 tài xế), đồng thời khắc phục lỗ hổng bỏ qua cảnh báo `DI < 0,80` trên DriverFast.
3. **Ưu tiên 3 (Q2) · Hoàn tất tuân thủ chuyển dữ liệu ra nước ngoài & minh bạch AI:** Xử lý 4 chặng chuyển dữ liệu ra nước ngoài phát hiện từ Ngày 6 (nộp hồ sơ Mẫu 09/10 Cục A05 theo Luật `91/2025/QH15` Đ.20 hoặc chuyển vùng/tắt SDK chưa xác minh) và triển khai nhãn minh bạch AI cho `A06` theo Luật `134/2025/QH15` Đ.11 và EU AI Act Đ.50.
4. **Ưu tiên 4 (Q3) · Khóa cổng thay đổi cấu hình G4 và bảo toàn bằng chứng kiểm toán bất biến:** Tích hợp bộ kiểm thử hồi quy tấn công (`>= 10` tình huống) và chữ ký phê duyệt trước phát hành vào CI/CD, kết hợp cơ chế niêm phong nhật ký bằng cây Merkle RFC 9162 + nhân chứng độc lập (`cong-nghe/niem_phong.py`).
5. **Ưu tiên 5 (Q4) · Đào tạo hành vi người dùng & kiểm toán độc lập Tuyến 3:** Đạt `>= 95%` nhân sự CSKH/vận hành (`100%` trưởng ca trực 24/7) vượt qua diễn tập quy trình sự cố và quy tắc cấm dán dữ liệu lên chatbot công cộng, sau đó thực hiện kiểm toán Tuyến 3 trình Ủy ban Kiểm toán HĐQT trước cuối năm 2027.

## Tổng hợp nguồn lực và giả định chi phí năm đầu

| Hạng mục | Giả định nguồn lực | Ước tính chi phí năm 1 *(giả định, chưa duyệt)* | Nguồn ngân sách đề xuất |
|---|---|---|---|
| Sổ tay sự cố, đàm phán hợp đồng NCC & hồ sơ xuyên biên giới (Q1–Q2) | 1.0 FTE Pháp chế/DPO/CHU_HT nội bộ + tư vấn pháp lý ngoài | `140 – 180 triệu VND` | Ngân sách Pháp chế & Tuân thủ |
| Kiểm định độc lập `CAP_3` & sandbox kiểm thử CI/CD cổng G4 (Q2–Q3) | 1.0 FTE Kiểm định + 0.5 FTE An ninh + hạ tầng staging | `~270 triệu VND` | Ngân sách Công nghệ & Rủi ro AI |
| Niêm phong nhật ký nhân chứng, đào tạo CSKH & kiểm toán Tuyến 3 (Q3–Q4) | 0.5 FTE An ninh + 0.5 FTE Kiểm toán nội bộ / rà soát độc lập ngoài | `~330 triệu VND` | Ngân sách Vận hành & Kiểm toán nội bộ |
| **Tổng cộng năm đầu (4 quý)** | **~3,5 FTE nhân sự nội bộ trải đều 4 quý** | **`~740 – 780 triệu VND` *(ước tính giả định)*** | **Trình HĐQT từ Quỹ Tuân thủ & Vận hành trọng yếu 2027** |

## Tên KPI chuẩn liên kết để đồng bộ với `kpi.csv` (gửi `Jay-Gabriel` & `AnK17-UIT`)

- `Thời gian khoanh vùng sự cố AI Mức 1 (phút)` (`SU_CO` · `CHU_HT`)
- `Tỷ lệ sự cố dữ liệu cá nhân chuyển DPO và Pháp chế trong 2 giờ` (`SU_CO` · `DPO`)
- `Tỷ lệ kiểm thử hồi quy thành công trước thay đổi cấu hình mô hình AI` (`AI` · `RR_AI`)
- `Tỷ lệ hệ thống AI cấp 3 hoàn tất kiểm định độc lập trước hạn` (`AI` · `RR_AI`)
- `Tỷ lệ bảng dữ liệu trọng yếu đạt đủ ba thuộc tính trên catalog` (`DU_LIEU` · `CHU_DL`)
- `Tỷ lệ yêu cầu chủ thể dữ liệu cá nhân xử lý đúng hạn Nghị định 356` (`DU_LIEU` · `DPO`)
- `Tỷ lệ hợp đồng nhà cung cấp AI đạt bảy điều khoản bắt buộc` (`BEN_THU_BA` · `PHAP_CHE`)
- `Tỷ lệ nhân sự vận hành và CSKH hoàn thành diễn tập sự cố và quy tắc AI tạo sinh` (`CON_NGUOI` · `CHU_HT`)
