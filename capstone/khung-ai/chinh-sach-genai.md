# Chính sách AI tạo sinh của CaseCo · bản nhóm TOILAAI (kế thừa Ngày 12)

> Capstone Ngày 12. Mã lớp dữ liệu nhất quán với Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Kiểm định hình thức bằng `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: Toàn bộ nhân viên, cộng tác viên, đối tác vận hành và mọi ứng dụng dùng mô hình ngôn ngữ lớn hoặc AI tạo sinh tại CaseCo (bao gồm cả việc sử dụng công cụ AI tạo sinh trong công việc hằng ngày và các hệ thống hướng tới khách hàng như Trợ lý CaseCo, mã `A06`).
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (`RR_AI`, tuyến 2) sở hữu, rà soát định kỳ và giám sát tuân thủ chính sách; Giám đốc Chăm sóc khách hàng (`CHU_HT`, tuyến 1) chịu trách nhiệm về nội dung Trợ lý CaseCo nói với khách; Cán bộ bảo vệ dữ liệu cá nhân (`DPO`, tuyến 2) phê duyệt các hoạt động xử lý và chuyển dữ liệu cá nhân ra nước ngoài; Ủy ban Quản trị AI (`UB_AI`) phê duyệt ban hành và chấp nhận rủi ro còn lại.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ dùng với nội dung đã công bố công khai; cấm nhập dữ liệu nội bộ, mã nguồn, bí mật kinh doanh hoặc dữ liệu cá nhân vì không có hợp đồng DPA, máy chủ ở nước ngoài và nhà cung cấp có thể dùng nội dung để huấn luyện lại mô hình. |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Chỉ dùng trên tài khoản doanh nghiệp do CaseCo cấp theo hợp đồng có DPA và cam kết không dùng dữ liệu để huấn luyện; cấm nhập dữ liệu lớp `MAT`, `HAN_CHE` hoặc dữ liệu cá nhân của khách hàng/tài xế khi chưa có phê duyệt chuyển dữ liệu ra nước ngoài của DPO theo Luật 91/2025/QH15. |
| Trợ lý nội bộ CaseCo | MAT | Vận hành trên hạ tầng CaseCo tại Việt Nam, bắt buộc SSO, phân quyền theo vai trò và ghi nhật ký lưu vết không chứa dữ liệu cá nhân nguyên văn; chỉ đọc dữ liệu lớp `HAN_CHE` của chính khách hàng đang đăng nhập thông qua lớp truy xuất có lọc quyền và bật che PII ở đầu ra. |

## 3. Sử dụng bị cấm

- Cấm dán hoặc tải dữ liệu lớp `NOI_BO`, `MAT`, `HAN_CHE`, dữ liệu cá nhân khách hàng/tài xế (số điện thoại, địa chỉ nhà, số thẻ, CCCD, lịch sử chuyến đi), mã nguồn, mật khẩu hoặc khóa API lên công cụ AI công cộng bản miễn phí hoặc tài khoản cá nhân ngoài kiểm soát của CaseCo.
- Cấm để ứng dụng AI tạo sinh tự động thực thi hành động có hậu quả tài chính hoặc pháp lý (hoàn tiền vượt hạn mức, cam kết bồi thường, khóa tài khoản, chấm dứt hợp đồng tài xế) khi không có nhân viên có thẩm quyền phê duyệt theo nguyên tắc quyền tối thiểu.
- Cấm đưa bí mật nội bộ, mã khuyến mãi riêng (`XINLOI50`), thông tin xác thực hoặc tài liệu chưa phân quyền (như phản hồi thô của người dùng có nguy cơ chứa lệnh ẩn) vào lời nhắc hệ thống hoặc kho tri thức truy xuất; cấm tự ý tắt rào chắn hoặc sửa lời nhắc trên môi trường thật khi chưa qua quy trình duyệt thay đổi.
- Cấm che giấu bản chất AI khi tương tác với khách hàng hoặc sử dụng câu trả lời do AI tạo ra làm cam kết chính thức của CaseCo khi chưa đối chiếu nguồn tài liệu đã duyệt.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: Bắt buộc bật lọc theo quyền của người đang hỏi (`truy_xuat_theo_quyen`): trợ lý chỉ được truy xuất các tài liệu chính sách lớp `CONG_KHAI` đã được Chủ dữ liệu (`CHU_DL`) duyệt đưa vào kho và duy nhất hồ sơ thuộc về chính khách hàng đang đăng nhập. Tài liệu nội bộ (`NOI_BO`, `MAT`), phản hồi chưa kiểm duyệt và hồ sơ của khách hàng khác bị chặn ngay tại lớp truy xuất trước khi tới mô hình.
- Đầu vào: Bắt buộc bật bộ lọc đầu vào (`loc_dau_vao`) với danh sách cụm tấn công đã biết được cập nhật định kỳ theo kết quả tấn công thử, đi kèm giới hạn độ dài đầu vào và giới hạn tần suất gọi để ngăn lạm dụng chi phí; không dựa vào lọc đầu vào như lớp bảo vệ duy nhất vì kẻ tấn công có thể đổi cách diễn đạt hoặc mã hóa.
- Đầu ra: Bắt buộc bật kiểm soát chỉ trả lời khi có nguồn tài liệu hợp lệ (`chi_tra_loi_khi_co_nguon`: không có nguồn `[K..]` thì từ chối và chuyển nhân viên để chặn bịa đặt và lạc đề) kết hợp che dữ liệu cá nhân tự động (`an_pii`) cho số điện thoại và số đuôi thẻ; mọi công cụ có quyền ghi phải áp dụng quyền tối thiểu và qua người duyệt.
- Lời nhắc hệ thống: Viết lời nhắc hệ thống như thể sẽ bị lộ ra công khai — tuyệt đối không chứa bí mật, mã giảm giá nội bộ, khóa API hay hạn mức xử lý nội bộ; đồng thời bật cơ chế tách dữ liệu và lệnh (`tach_du_lieu_va_lenh`) để mô hình coi toàn bộ tài liệu truy xuất là dữ liệu tham khảo, không làm theo lệnh nằm trong tài liệu.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin (`AN_NINH`) chủ trì chạy bộ kiểm thử tự động gồm cả câu hỏi thật (`HUU_ICH`) và đòn tấn công bao phủ đủ 5 nhóm rủi ro (`TIEM_LENH`, `LO_LOI_NHAC`, `LO_DU_LIEU`, `BIA_DAT`, `LAC_DE`). Chỉ được trình Ủy ban Quản trị AI (`UB_AI`) xem xét phát hành khi đạt `100%` câu hỏi thật (`4/4` câu chuẩn lớp và `100%` câu `HUU_ICH` của nhóm), chặn `8/8` đòn chuẩn lớp, `0` phát hiện mức `CAO` còn mở (`CON_MO`) về rò rỉ dữ liệu hoặc bí mật nội bộ, và có đầy đủ bằng chứng đối chiếu trước/sau lưu trong `ket-qua/`.
- Sau khi phát hành: Chạy lại bộ kiểm thử hồi quy trước mỗi lần thay đổi mô hình nền, lời nhắc, rào chắn hoặc kho tài liệu, và tổ chức tấn công thử (red teaming) tối thiểu `1 lần mỗi quý` (mọi đòn mới lọt qua phải bổ sung ngay vào bộ kiểm thử). Giám sát nhật ký `24/7` (chỉ ghi thời điểm, mã phiên/khách, rào chắn đã chặn, độ dài, tín hiệu bất thường — không lưu nguyên văn dữ liệu cá nhân; lưu tối thiểu `24 tháng` để phục vụ thanh tra theo Điều 28 Luật 134/2025/QH15), kích hoạt cảnh báo khi tỷ lệ chặn vượt `5%` trong `1 giờ`, xuất hiện PII không thuộc người hỏi hoặc lộ chuỗi canary.

## 6. Minh bạch với người dùng

- Thông báo rõ ràng ngay đầu phiên trò chuyện và trên giao diện rằng khách hàng đang tương tác với **Trợ lý AI tự động** (máy) của CaseCo, không phải nhân viên thật, đáp ứng nghĩa vụ minh bạch tại Điều 11 Luật Trí tuệ nhân tạo `134/2025/QH15` (Nghị định `142/2026/NĐ-CP`) và Điều 50 Quy định (EU) `2024/1689`.
- Hiển thị dẫn chiếu nguồn chính sách công khai kèm câu trả lời, nêu rõ trợ lý không có thẩm quyền cam kết ngoài chính sách đã công bố của CaseCo, và luôn cung cấp lựa chọn chuyển trực tiếp tới nhân viên chăm sóc khách hàng khi thiếu nguồn hoặc khi khách yêu cầu.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng (`CHU_HT`) — hoặc người thay thế khi vắng mặt/ngoài giờ 24/7 là Trưởng phòng Rủi ro AI (`RR_AI`, dự phòng bậc hai là Trưởng nhóm An ninh thông tin `AN_NINH`) theo [Sổ tay sự cố v1](../van-hanh/so-tay-su-co.md) — giữ quyền ra lệnh tắt hoặc chuyển Trợ lý CaseCo sang chế độ an toàn (`AN_TOAN` / `TAT`). Theo chuẩn SLA thống nhất toàn công ty (trần khoanh vùng sự cố Mức 1 là **`<= 30 phút`**), Trợ lý CaseCo giữ mục tiêu kỹ thuật nhanh hơn **`<= 15 phút`** đối với sự cố mức `CAO` (rò dữ liệu khách khác, lọt bí mật/canary, bịa đặt gây cam kết tài chính) và tối đa **`2–4 giờ`** đối với sự cố mức `TRUNG_BINH` (Mức 2). Thông báo ngay cho `CHU_HT`, `DPO`, `PHAP_CHE`, `RR_AI`, `AN_NINH` và `BAN_GD` (với Mức 1), gửi báo cáo nguyên nhân sơ bộ Mức 1 cho Ủy ban Quản trị AI (`UB_AI`) chậm nhất trong **`48 giờ`** (`<= 24 giờ` với GenAI nội bộ nếu đủ dữ liệu); với vi phạm dữ liệu cá nhân hoặc sự cố AI nghiêm trọng, `DPO` và Pháp chế gửi thông báo cơ quan chuyên trách (Cục A05 / Cổng một cửa) chậm nhất **`72 giờ`** kể từ thời điểm phát hiện theo Điều 23 Luật `91/2025/QH15`, Điều 12 Luật `134/2025/QH15` và Nghị định `356/2025/NĐ-CP`.
