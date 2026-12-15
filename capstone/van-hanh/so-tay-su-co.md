# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm TOILAAI

> Capstone Ngày 13 (bản v0 trước diễn tập; sẽ rà và cập nhật sau Bước 5 diễn tập sự cố). Một trang vận hành nhanh; kiểm định hình thức bằng `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách hàng/tài xế; gây thiệt hại tài chính hoặc an toàn; bị lan truyền ra công chúng hoặc cơ quan quản lý | Chỉ huy sự cố (`CHU_HT`), `DPO`, `PHAP_CHE`, `RR_AI`, `AN_NINH`, `BAN_GD` | Tối đa `30 phút` kể từ khi phát hiện |
| 2 | Hệ thống AI vượt ngưỡng dừng (`DI`, `PSI`, tỷ lệ khớp); trả lời sai lặp lại ảnh hưởng nhiều khách; suýt gây thất thoát tiền hoặc thay đổi cấu hình không qua phê duyệt | Chủ hệ thống (`CHU_HT`), `RR_AI`, `AN_NINH` (báo ngay `DPO` và `PHAP_CHE` nếu có yếu tố dữ liệu cá nhân) | Trong ngày (tối đa `4 giờ` với sự cố AI vượt ngưỡng dừng) |
| 3 | Lỗi đơn lẻ phạm vi hẹp, không liên quan dữ liệu cá nhân, không gây thiệt hại tài chính và đã có hướng xử lý tạm | Chủ hệ thống (`CHU_HT`) | Trong tuần (`<= 7 ngày làm việc`) |

*Quy tắc không ngoại lệ:* Bất kỳ sự cố nào có dữ liệu cá nhân bị lộ, bị dùng sai mục đích hoặc bị đưa ra ngoài đều phải báo ngay cho `DPO` và `PHAP_CHE`, bất kể lỗi về mặt vận hành có vẻ nhỏ.

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng (`CHU_HT`) đối với Trợ lý CaseCo (`A06`) hoặc Chủ hệ thống nghiệp vụ tương ứng trong danh mục AI; người thay thế khi vắng mặt hoặc ngoài giờ hành chính 24/7 là Trưởng phòng Rủi ro AI (`RR_AI`), dự phòng bậc hai là Trưởng nhóm An ninh thông tin (`AN_NINH`) — tại mỗi thời điểm chỉ có duy nhất một chỉ huy, có toàn quyền ra lệnh tắt hoặc chuyển hệ thống sang chế độ an toàn.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (`DPO`, tuyến 2) — đánh giá nghĩa vụ thông báo vi phạm dữ liệu cá nhân, theo dõi đồng hồ `72 giờ`, soạn hồ sơ thông báo gửi cơ quan chuyên trách và thông báo tới khách hàng bị ảnh hưởng.
- Kỹ thuật: Trưởng nhóm An ninh thông tin (`AN_NINH`) chủ trì bảo toàn nhật ký, điều tra phạm vi từ log và kiểm chứng cấu hình khoanh vùng; Nhóm phát triển trợ lý (`NHOM_PT`) thực thi lệnh khoanh vùng, truy tìm nguyên nhân và sửa lỗi theo chỉ đạo của Chỉ huy sự cố (không sở hữu rủi ro, không tự ý đóng sự cố).
- Pháp chế: Trưởng phòng Pháp chế (`PHAP_CHE`, tuyến 2) — thẩm định nghĩa vụ pháp lý, kích hoạt điều khoản với nhà cung cấp bên thứ ba (`NCC`) và rà soát toàn bộ thông báo gửi cơ quan quản lý, khách hàng và báo chí.
- Truyền thông: Trưởng phòng Truyền thông (`TRUYEN_THONG`) — người phát ngôn duy nhất với báo chí và mạng xã hội; soạn thông cáo ngắn gọn chỉ dựa trên sự kiện nhật ký chứng minh được, trình `PHAP_CHE` rà soát và `BAN_GD` phê duyệt trước khi phát hành.

## 3. Ba mươi phút đầu

- **Khoanh vùng ngay trong tối đa `30 phút`**: Chỉ huy sự cố ra lệnh tắt trợ lý (`TAT`) hoặc chuyển sang chế độ an toàn (`AN_TOAN` chỉ trả lời chính sách công khai) ngay khi xác nhận nguy cơ — không chờ điều tra xong nguyên nhân gốc mới khoanh vùng.
- **Mở phiếu sự cố với đúng một chỉ huy và chốt mốc `T0`**: Ghi nhận thời điểm phát hiện (`T0` — mốc bắt đầu chạy đồng hồ `72 giờ`), phân loại mức sơ bộ và lập kênh điều phối duy nhất để tránh nhiều người cùng ra lệnh.
- **Báo ngay tuyến 2 và lãnh đạo theo bảng mức**: Thông báo ngay cho `DPO` và `PHAP_CHE` nếu có bất kỳ dấu hiệu dữ liệu cá nhân nào, đồng thời báo `RR_AI`, `AN_NINH` và `BAN_GD` (với sự cố Mức 1).
- **Bảo toàn nguyên vẹn nhật ký và cấu hình hiện trường**: `AN_NINH` sao lưu ngay nhật ký hội thoại, nhật ký thay đổi và cấu hình đang chạy, lập điểm kiểm niêm phong bất biến; tuyệt đối cấm xóa log, "dọn" dữ liệu hoặc triển khai đè bản mới trước khi hoàn tất sao lưu bằng chứng.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Khi phát hiện vi phạm bảo vệ dữ liệu cá nhân có thể gây tổn hại cho chủ thể dữ liệu theo Điều 23 Luật Bảo vệ dữ liệu cá nhân `91/2025/QH15` và Nghị định `356/2025/NĐ-CP`, `DPO` soạn và phối hợp `PHAP_CHE` gửi thông báo tới cơ quan chuyên trách (Cục A05) **chậm nhất `72 giờ` kể từ thời điểm phát hiện** (gửi trước thông tin đã xác minh từ nhật ký gồm loại dữ liệu, số người bị ảnh hưởng, hậu quả và biện pháp khoanh vùng, sau đó cập nhật bổ sung; nếu là sự cố AI nghiêm trọng đồng thời báo cáo qua cổng một cửa theo Điều 12 Luật Trí tuệ nhân tạo `134/2025/QH15`).
- Khách bị ảnh hưởng: Sau khi Chủ dữ liệu (`CHU_DL`) và `AN_NINH` xác nhận chính xác danh sách khách hàng và phạm vi dữ liệu thực sự bị lộ từ nhật ký (bao gồm cả trường không được bộ che PII che hết), `DPO` và `PHAP_CHE` duyệt nội dung thông báo (dữ liệu nào bị lộ, thời gian xảy ra, biện pháp khoanh vùng, khuyến nghị bảo vệ tài khoản và đầu mối hỗ trợ), `CHU_HT` tổ chức thông báo trực tiếp tới từng khách bị ảnh hưởng theo Nghị định `356/2025/NĐ-CP`.
- Nhà cung cấp và đối tác: `PHAP_CHE` phối hợp `AN_NINH` gửi văn bản thông báo sự cố tới nhà cung cấp liên quan (như NovaLM) yêu cầu bảo toàn log phía nhà cung cấp và hỗ trợ điều tra theo hợp đồng; mọi thông tin gửi ra công chúng/đối tác phải do `TRUYEN_THONG` phát ngôn duy nhất sau khi `PHAP_CHE` rà soát và không suy đoán nguyên nhân hay đổ lỗi cho nhà cung cấp.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: Lưu nguyên bản bất biến gồm nhật ký hội thoại đầy đủ, nhật ký thay đổi cấu hình, tệp cấu hình trước và sau khoanh vùng, kết quả chạy lại kiểm thử chặn (`ket-qua/`), điểm kiểm niêm phong chuỗi băm/cây Merkle có nhân chứng độc lập, phiếu sự cố và bản sao các thông báo đã gửi kèm dấu thời gian. `AN_NINH` chịu trách nhiệm bảo toàn bản sao bất biến và phân quyền đọc cho tuyến 2/Kiểm toán nội bộ; `RR_AI` lưu sổ sự cố tập trung. Thời hạn lưu giữ tối thiểu **`24 tháng`** cho nhật ký vận hành/truy cập (Nghị định `53/2022` Đ.27 và Điều 28 Luật `134/2025/QH15`) và **`36 tháng`** cho hồ sơ tái hiện sự cố AI trọng yếu.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: `RR_AI` chủ trì họp rút kinh nghiệm (post-mortem tập trung vào lỗ hổng quản trị, không quy kết cá nhân) chậm nhất **`5 ngày làm việc`** sau khi khoanh vùng (báo cáo nguyên nhân sơ bộ Mức 1 trình `UB_AI` trong **`48 giờ`**), với sự tham gia của `CHU_HT`, `CHU_DL`, `DPO`, `AN_NINH`, `PHAP_CHE` và `NHOM_PT`. Hệ thống chỉ được phép chạy lại khi thỏa đủ 4 điều kiện: (1) khắc phục lỗ hổng gốc qua phiếu thay đổi chính thức cổng G4; (2) chạy lại bộ kiểm thử hồi quy xác nhận `0` câu còn lộ và `100%` câu hỏi thật đạt yêu cầu; (3) chốt danh sách hành động khắc phục có chủ nghiệp vụ/tuyến 2, thời hạn và bằng chứng đóng; (4) được **Ủy ban Quản trị AI (`UB_AI`)** phê duyệt bằng văn bản đối với sự cố Mức 1 (hoặc `CHU_HT` + `RR_AI` đối với sự cố Mức 2).
