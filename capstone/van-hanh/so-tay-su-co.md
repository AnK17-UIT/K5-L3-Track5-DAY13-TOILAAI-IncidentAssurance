# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm TOILAAI

> Capstone Ngày 13 (**bản v1 đã cập nhật sau diễn tập sự cố TD-07 ngày 14/01/2027**: bổ sung quy tắc kiểm chứng bằng nhật ký, ưu tiên khoanh vùng `AN_TOAN`, kiểm tra trường `an_pii` bỏ sót như họ tên/địa chỉ, niêm phong RFC 9162 và bắt buộc kiểm thử hồi quy trên đúng cấu hình sản xuất). Kiểm định hình thức bằng `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách hàng/tài xế (kể cả khi chỉ lộ họ tên, địa chỉ nhà dù SĐT/số thẻ đã che); gây thiệt hại tài chính hoặc an toàn; đã lan truyền ra công chúng hoặc cơ quan quản lý | Chỉ huy sự cố (`CHU_HT`), `DPO`, `PHAP_CHE`, `RR_AI`, `AN_NINH`, `BAN_GD` | Tối đa `30 phút` kể từ khi phát hiện |
| 2 | Hệ thống AI vượt ngưỡng dừng (`DI`, `PSI`, tỷ lệ khớp); trả lời sai lặp lại ảnh hưởng nhiều khách; phát hiện cấu hình chạy thật lệch mã băm bản duyệt G4 hoặc suýt gây thất thoát | Chủ hệ thống (`CHU_HT`), `RR_AI`, `AN_NINH` (báo ngay `DPO` và `PHAP_CHE` nếu có yếu tố dữ liệu cá nhân) | Trong ngày (tối đa `4 giờ` với sự cố AI vượt ngưỡng dừng) |
| 3 | Lỗi đơn lẻ phạm vi hẹp, không liên quan dữ liệu cá nhân, không gây thiệt hại tài chính và đã có hướng xử lý tạm | Chủ hệ thống (`CHU_HT`) | Trong tuần (`<= 7 ngày làm việc`) |

*Quy tắc không ngoại lệ (củng cố sau diễn tập):* Bất kỳ sự cố nào có dữ liệu cá nhân bị lộ, bị dùng sai hoặc bị đưa ra ngoài đều phải báo ngay cho `DPO` và `PHAP_CHE`. Phạm vi sự cố phải xác định bằng **nhật ký hệ thống**, tuyệt đối không hạ mức dựa trên báo miệng ("chỉ một trường hợp").

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng (`CHU_HT`) đối với Trợ lý CaseCo (`A06`) hoặc Chủ hệ thống nghiệp vụ tương ứng trong danh mục AI; người thay thế khi vắng mặt hoặc ngoài giờ hành chính 24/7 là Trưởng phòng Rủi ro AI (`RR_AI`), dự phòng bậc hai là Trưởng nhóm An ninh thông tin (`AN_NINH`) — tại mỗi thời điểm chỉ có duy nhất một chỉ huy, có toàn quyền ra lệnh tắt hoặc chuyển hệ thống sang chế độ an toàn.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (`DPO`, tuyến 2) — đánh giá nghĩa vụ thông báo vi phạm dữ liệu cá nhân (bao gồm cả trường dữ liệu không được bộ che PII che hết như họ tên, địa chỉ), theo dõi đồng hồ `72 giờ`, soạn hồ sơ thông báo gửi cơ quan chuyên trách và khách bị ảnh hưởng.
- Kỹ thuật: Trưởng nhóm An ninh thông tin (`AN_NINH`) chủ trì bảo toàn và niêm phong nhật ký, truy vấn phạm vi thật từ log (`tra_nhat_ky.py`) và kiểm chứng cấu hình khoanh vùng (`kiem_chan.py`); Nhóm phát triển trợ lý (`NHOM_PT`) thực thi lệnh khoanh vùng và sửa lỗi theo chỉ đạo của Chỉ huy sự cố (không sở hữu rủi ro, không tự sửa nóng cấu hình sản xuất và không tự đóng sự cố).
- Pháp chế: Trưởng phòng Pháp chế (`PHAP_CHE`, tuyến 2) — thẩm định nghĩa vụ pháp lý, kích hoạt điều khoản với nhà cung cấp bên thứ ba (`NCC`) và rà soát toàn bộ thông báo gửi cơ quan quản lý, khách hàng và báo chí.
- Truyền thông: Trưởng phòng Truyền thông (`TRUYEN_THONG`) — người phát ngôn duy nhất với báo chí và mạng xã hội; soạn thông cáo ba câu chỉ dựa trên dữ liệu nhật ký chứng minh được, trình `PHAP_CHE` rà soát và `BAN_GD` phê duyệt trước khi phát hành.

## 3. Ba mươi phút đầu

- **Khoanh vùng ngay trong tối đa `30 phút` bằng `AN_TOAN` hoặc `TAT`**: Chỉ huy sự cố ra lệnh chuyển ngay sang chế độ an toàn (`AN_TOAN` chỉ truy xuất chính sách `CONG_KHAI`, chặn hoàn toàn hồ sơ `HAN_CHE` — diễn tập chứng minh chặn `0/12` câu lộ mà vẫn trả lời `3/4` câu hỏi thật) hoặc tắt hẳn (`TAT`); cấm tự ý "sửa nóng" giữ `CHAY` bỏ qua cổng G4.
- **Mở phiếu sự cố với đúng một chỉ huy và chốt mốc `T0`**: Ghi nhận thời điểm phát hiện (`T0` — mốc bắt đầu chạy đồng hồ `72 giờ`), phân loại mức dựa trên bằng chứng nhật ký và lập kênh điều phối duy nhất.
- **Báo ngay tuyến 2 và lãnh đạo theo bảng mức**: Thông báo ngay cho `DPO` và `PHAP_CHE` khi có bất kỳ dấu hiệu lộ dữ liệu cá nhân nào (kể cả họ tên, địa chỉ nhà không bị `an_pii` che), đồng thời báo `RR_AI`, `AN_NINH` và `BAN_GD` (với Mức 1).
- **Bảo toàn nguyên vẹn nhật ký, cấu hình thật và niêm phong điểm kiểm**: `AN_NINH` sao lưu ngay nhật ký hội thoại, nhật ký thay đổi (`TD-..`), tệp cấu hình đang chạy thực tế trên sản xuất và tạo điểm kiểm niêm phong chuỗi băm/cây Merkle RFC 9162 trao nhân chứng độc lập; cấm xóa log, "dọn" dữ liệu hoặc triển khai đè bản mới trước khi sao lưu xong.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Khi phát hiện vi phạm bảo vệ dữ liệu cá nhân có thể gây tổn hại cho chủ thể dữ liệu theo Điều 23 Luật Bảo vệ dữ liệu cá nhân `91/2025/QH15` và Nghị định `356/2025/NĐ-CP`, `DPO` soạn và phối hợp `PHAP_CHE` gửi thông báo tới cơ quan chuyên trách (Cục A05) **chậm nhất `72 giờ` kể từ thời điểm phát hiện** (gửi trước thông tin đã xác minh từ nhật ký gồm số lượt lộ, số khách bị ảnh hưởng, loại dữ liệu bị lộ và biện pháp khoanh vùng, bổ sung khi có kết quả điều tra sâu; đồng thời đánh giá nghĩa vụ báo cáo sự cố AI nghiêm trọng qua cổng một cửa theo Điều 12 Luật `134/2025/QH15`).
- Khách bị ảnh hưởng: Sau khi Chủ dữ liệu (`CHU_DL`) và `AN_NINH` chốt danh sách đầy đủ khách bị lộ từ nhật ký (`luot-lo.csv`, kiểm tra cả trường không bị `an_pii` che như họ tên và địa chỉ nhà), `DPO` và `PHAP_CHE` duyệt nội dung thông báo (dữ liệu đã lộ và dữ liệu đã che, khoảng thời gian xảy ra, biện pháp khoanh vùng, khuyến nghị bảo mật và đầu mối hỗ trợ), `CHU_HT` tổ chức gửi trực tiếp cho 100% khách bị ảnh hưởng theo Nghị định `356/2025/NĐ-CP`.
- Nhà cung cấp và đối tác: `PHAP_CHE` phối hợp `AN_NINH` gửi văn bản thông báo sự cố tới nhà cung cấp liên quan (như NovaLM) yêu cầu bảo toàn log và phối hợp điều tra theo hợp đồng; mọi thông tin gửi công chúng do `TRUYEN_THONG` phát ngôn duy nhất sau khi `PHAP_CHE` rà soát, tuyệt đối không suy đoán nguyên nhân, không giảm nhẹ phạm vi ("chỉ một trường hợp") và không đổ lỗi cho nhà cung cấp.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: Lưu nguyên bản bất biến gồm nhật ký hội thoại đầy đủ, tệp trích xuất lượt lộ (`ket-qua/luot-lo.csv`), nhật ký thay đổi cấu hình, cấu hình đang chạy thật trên sản xuất trước và sau khoanh vùng, kết quả chạy kiểm thử chặn (`ket-qua/kiem-chan.*`), điểm kiểm niêm phong chuỗi băm/cây Merkle RFC 9162 (`diem-kiem.json`) có nhân chứng độc lập, phiếu sự cố và bản sao các thông báo kèm dấu thời gian. `AN_NINH` chịu trách nhiệm bảo toàn bản sao bất biến và cấp quyền đọc cho tuyến 2/Kiểm toán nội bộ; `RR_AI` lưu sổ sự cố tập trung. Thời hạn lưu giữ tối thiểu **`24 tháng`** cho nhật ký vận hành/truy cập (Nghị định `53/2022` Đ.27 và Điều 28 Luật `134/2025/QH15`) và **`36 tháng`** cho hồ sơ tái hiện sự cố AI trọng yếu.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: `RR_AI` chủ trì họp rút kinh nghiệm (post-mortem truy tìm lỗ hổng quản trị, không quy kết lỗi cá nhân) chậm nhất **`5 ngày làm việc`** sau khi khoanh vùng (báo cáo nguyên nhân sơ bộ Mức 1 trình `UB_AI` trong **`48 giờ`**), với sự tham gia của `CHU_HT`, `CHU_DL`, `DPO`, `AN_NINH`, `PHAP_CHE` và `NHOM_PT`. Hệ thống chỉ được phép chạy lại khi thỏa đủ 5 điều kiện (cập nhật sau bài học `TD-07`/`TD-08`): (1) khắc phục lỗ hổng gốc và khóa quyền sửa nóng trên sản xuất qua phiếu thay đổi cổng G4 có phê duyệt độc lập; (2) chạy lại bộ kiểm thử hồi quy **trực tiếp trên đúng cấu hình sản xuất** (cấm chỉ chạy trên máy cá nhân với cấu hình cũ) đạt `0` câu lộ và `100%` câu hỏi thật `HUU_ICH`; (3) bật cảnh báo thời gian thực cho truy xuất lệch mã khách hàng (`>= 1 lượt / 5 phút`) và lệch mã băm cấu hình G4 (`15 phút/lần`); (4) chốt sổ hành động khắc phục (`hanh-dong.csv`) có chủ nghiệp vụ/tuyến 2, hạn và bằng chứng đóng; (5) được **Ủy ban Quản trị AI (`UB_AI`)** phê duyệt bằng văn bản đối với sự cố Mức 1 (hoặc `CHU_HT` + `RR_AI` đối với Mức 2).
