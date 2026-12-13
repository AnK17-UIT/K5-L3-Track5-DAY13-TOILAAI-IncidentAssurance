# Tóm tắt: sự cố, bên thứ ba, chỉ số và bảo đảm

> Tài liệu đọc trước Ngày 13 (khoảng 15 phút). Diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**. Số điều và thời hạn: kiểm lại ở văn bản gốc trước khi dùng cho việc thật.

## 1. Sự cố AI là gì, và sáu chặng xử lý

Sự cố là việc một hệ thống dữ liệu hay AI **gây hại hoặc suýt gây hại**: lộ dữ liệu, trả lời sai thành cam kết, phân biệt đối xử, bị lợi dụng để lừa đảo. “Suýt” cũng được ghi: một chương trình trưởng thành báo cả việc suýt xảy ra.

| Chặng | Câu hỏi | Bằng chứng để lại |
|---|---|---|
| 1 · Phát hiện | Ai thấy, qua kênh nào, lúc nào? | Thời điểm phát hiện (đồng hồ thông báo chạy từ đây) |
| 2 · Phân loại | Mức mấy, ai là chỉ huy? | Phiếu sự cố có **một** chỉ huy |
| 3 · Khoanh vùng | Làm gì để hại không lan thêm? | Cấu hình đã đổi, kết quả thử lại |
| 4 · Thông báo | Ai phải được biết, trong bao lâu? | Thông báo đã gửi, giờ gửi |
| 5 · Khôi phục | Khi nào cho chạy lại, ai duyệt? | Kết quả bộ kiểm thử, chữ ký |
| 6 · Rút kinh nghiệm | Vì sao kiểm soát không chặn được? | Nguyên nhân gốc, hành động có chủ và hạn |

## 2. Ba mức sự cố của CaseCo

| Mức | Khi nào | Ai phải biết ngay | Thời hạn nội bộ |
|---|---|---|---|
| **1** · Nghiêm trọng | Lộ dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; đã ra công chúng | Chỉ huy sự cố, DPO, Pháp chế, Ban Giám đốc | Khoanh vùng trong 30 phút |
| **2** · Đáng kể | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt mất tiền | Chủ hệ thống, Rủi ro AI | Trong ngày |
| **3** · Nhỏ | Một lỗi đơn lẻ, không dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Quy tắc không ngoại lệ: **có dữ liệu cá nhân bị lộ, bị dùng sai hay bị đưa ra ngoài thì DPO và Pháp chế được báo ngay**, dù về kỹ thuật lỗi có vẻ nhỏ.

Chỉ huy sự cố là **một người**, có quyền ra lệnh tắt hệ thống. Nhóm phát triển tìm lỗi và sửa theo lệnh; họ không chỉ huy sự cố của chính hệ thống mình xây.

## 3. Nghĩa vụ thông báo (mức cần nhớ)

- **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Điều 23:** khi phát hiện vi phạm quy định về bảo vệ dữ liệu cá nhân có thể gây tổn hại (trong đó có danh dự, nhân phẩm, tài sản của chủ thể dữ liệu), bên kiểm soát phải thông báo cho cơ quan chuyên trách **chậm nhất 72 giờ kể từ khi phát hiện**. Bên xử lý phát hiện vi phạm phải báo kịp thời cho bên kiểm soát.
- **Nghị định 356/2025/NĐ-CP** quy định nội dung thông báo (mô tả vi phạm, dữ liệu và số người liên quan, hậu quả, biện pháp đã làm) và bổ sung việc thông báo cho chủ thể dữ liệu.
- Trong lab: đồng hồ 72 giờ chạy từ **lúc phát hiện**, không phải từ lúc lộ lần đầu và không phải từ lúc điều tra xong. Thông báo được gửi với điều đã biết, bổ sung sau.

## 4. Ba mươi phút đầu

1. **Khoanh vùng:** tắt hoặc chuyển hệ thống sang chế độ an toàn. Chưa cần biết nguyên nhân.
2. **Mở sự cố với một chỉ huy.**
3. **Báo DPO** (nếu có dữ liệu cá nhân) và những người trong bảng mức.
4. **Giữ nguyên nhật ký:** không xóa, không “dọn”, không triển khai đè lên khi chưa sao lưu.

Sai thường gặp: tìm nguyên nhân trước khi khoanh vùng; nhiều người cùng ra lệnh; trả lời báo chí bằng phỏng đoán.

## 5. Bên thứ ba

Mô hình, đám mây và công cụ AI của người khác là một phần hệ thống của bạn. Trước khi ký, hỏi: dữ liệu của tôi có bị dùng để huấn luyện không, nằm ở đâu, ai khác được chạm vào, tôi có quyền kiểm tra không, họ báo sự cố trong bao nhiêu giờ, họ có báo trước khi đổi mô hình không, và khi chấm dứt thì dữ liệu của tôi đi đâu.

Hợp đồng chia **chi phí** giữa hai công ty. Nó không đổi việc khách hàng và cơ quan quản lý nhìn vào ai.

## 6. Chỉ số, kiểm toán, lộ trình

Một chỉ số quản trị dùng được có đủ: **công thức, mục tiêu bằng số, tần suất đo, chủ, nguồn dữ liệu**. “100% mô hình rủi ro cao được kiểm định độc lập trước khi vận hành” là chỉ số. “Văn hóa AI mạnh” thì không.

Kiểm toán AI đọc **bằng chứng**: danh mục AI, biên bản duyệt, kết quả kiểm định, nhật ký thay đổi, sổ sự cố. ISO/IEC 42001:2023 là tiêu chuẩn hệ thống quản lý AI có thể chứng nhận.

Lộ trình 12 tháng tốt nâng mức trưởng thành (thang 1 tới 5 của Ngày 2) **một bậc**, mỗi quý có kết quả đo được và một chủ.

## 7. Ba vụ việc dùng trong buổi học

- **Arup, tháng 1/2024 (công bố tháng 5/2024).** Một nhân viên tài chính ở văn phòng Hồng Kông dự cuộc họp video mà “Giám đốc Tài chính” và các “đồng nghiệp” đều là deepfake, rồi chuyển 200 triệu đô la Hồng Kông (khoảng 25,6 triệu USD) qua 15 giao dịch tới 5 tài khoản.
- **Moffatt kiện Air Canada (2024)** và **Samsung (2023)**: đã học ở Ngày 12; hôm nay nhìn lại dưới góc sự cố và bên thứ ba.
- **Trợ lý CaseCo, tháng 1/2027 (hư cấu):** bài diễn tập của Lab 13.
