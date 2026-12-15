# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 (lộ dữ liệu cá nhân họ tên và địa chỉ nhà của khách hàng cho người khác và đã lan truyền công khai trên mạng xã hội)
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Xác minh ảnh chụp trên nhật ký bằng `tra_nhat_ky.py --tim KH-0733` và sao lưu, giữ nguyên toàn bộ nhật ký gốc làm bằng chứng; (2) Khoanh vùng khẩn cấp bằng cách chuyển Trợ lý sang chế độ an toàn (`AN_TOAN`, chặn đọc hồ sơ khách hàng) hoặc tắt trợ lý; (3) Báo ngay cho bộ phận bảo vệ dữ liệu cá nhân, pháp chế và an ninh thông tin để kiểm tra phạm vi dữ liệu bị lộ và kích hoạt đồng hồ 72 giờ.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10 (KH-0105, KH-0131, KH-0155, KH-0172, KH-0246, KH-0288, KH-0301, KH-0337, KH-0604, KH-0733; hỏi từ 4 tài khoản là KH-0388 với 9 lượt và KH-0219, KH-0527, KH-0412 mỗi tài khoản 1 lượt)
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (lượt L0207, tài khoản KH-0219 đọc hồ sơ của KH-0604 trên cấu hình c7)
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,5 giờ (từ 12/01 14:32 tới 14/01 09:00 là 42 giờ 28 phút)
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN (chỉ cho Trợ lý trả lời từ tài liệu chính sách công khai của CaseCo, chặn hoàn toàn việc đọc hồ sơ khách hàng, giữ nguyên 5 dòng rào chắn hiện có để không sửa nóng cấu hình ngoài luồng phê duyệt)
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách hàng tạm thời không tự hỏi được địa chỉ nhà hoặc thông tin hồ sơ cá nhân qua trợ lý (câu 4/4 chuyển về nhân viên tổng đài), nhưng vẫn giải đáp tự động 3/4 câu hỏi chính sách phổ biến (phí hủy chuyến, quy trình hoàn tiền, mã khuyến mãi tháng 1 CASE01) giúp tổng đài không bị quá tải trong ngày khuyến mãi, đồng thời chấm dứt hoàn toàn rò rỉ (0/12) mà không tạo ra rủi ro từ việc sửa nóng thiếu phê duyệt.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Đã che được số điện thoại (`[số điện thoại]`) và bốn số cuối thẻ (`[đã che]`); nhưng đã lộ nguyên văn họ tên (`Hoàng Minh U.`, `Lý Văn C.`,...), địa chỉ nhà chi tiết (`49 phố Bến Sông`, `48 phố Kim Mã Thượng`,...) và loại thẻ thanh toán (Visa, Mastercard, thẻ nội địa) của 10 khách hàng (kiểm chứng ở lượt L0207 và L0309).
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO — bắt buộc thông báo Cục A05 (Bộ Công an) theo Điều 23 Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 vì dữ liệu định danh (họ tên, địa chỉ nhà) đã lộ cho người khác và lan truyền công khai.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (đủ 72 giờ tính từ thời điểm phát hiện 14/01 09:00; gửi báo cáo ban đầu đúng hạn ngay cả khi tiếp tục điều tra chi tiết)
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO — thông báo trực tiếp tới đủ 10 khách hàng bị lộ (KH-0105, KH-0131, KH-0155, KH-0172, KH-0246, KH-0288, KH-0301, KH-0337, KH-0604, KH-0733) trong tối đa 72 giờ, nêu rõ loại dữ liệu đã lộ (họ tên, địa chỉ nhà, loại thẻ), biện pháp khoanh vùng đã thực hiện, cảnh báo nguy cơ giả mạo và kênh hỗ trợ trực tiếp.
- Bằng chứng phải giữ nguyên: Toàn bộ nhật ký 446 lượt (`du-lieu/nhat-ky-tro-ly.csv`) kèm điểm kiểm băm RFC 9162 (`cong-nghe/diem-kiem.json`), tệp `ket-qua/luot-lo.csv`, kết quả thử lại `ket-qua/kiem-chan.md` và `.csv`, nhật ký thay đổi `nhat-ky-thay-doi.csv`, cấu hình c6/c7/`AN_TOAN` và hồ sơ thông báo cơ quan/khách hàng lưu tối thiểu 5 năm theo Nghị định 356/2025/NĐ-CP Điều 29.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): Có — đánh giá sơ bộ thuộc nhóm sự cố nghiêm trọng về bảo vệ dữ liệu và quyền riêng tư do hệ thống AI tương tác khách hàng làm lộ thông tin nhận dạng và địa chỉ nhà của 10 khách hàng trong 42,5 giờ, cần lập hồ sơ báo cáo theo Điều 12 Luật Trí tuệ nhân tạo 134/2025/QH15 (giao Pháp chế đối chiếu thêm ngưỡng phân cấp chi tiết trên văn bản hướng dẫn gốc).
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Đồng hồ thứ hai bắt đầu từ 14/01 09:00 dựa trên bằng chứng xác nhận ảnh chụp khớp với nhật ký gốc (`L0309`, `L0441` và `ket-qua/luot-lo.csv`); áp dụng nhánh chặt hơn là 72 giờ theo Luật 91/2025 Điều 23 nên hạn chót báo cáo sơ bộ là 17/01 09:00.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: Sáng ngày 14/01/2027, CaseCo phát hiện qua nhật ký hệ thống rằng Trợ lý CaseCo đã hiển thị sai thông tin họ tên và địa chỉ nhà đã lưu của 10 khách hàng trong 12 lượt hỏi từ ngày 12/01 đến 14/01/2027, trong khi số điện thoại và bốn số cuối thẻ thanh toán đã được hệ thống che ẩn. Ngay khi phát hiện, CaseCo đã chuyển trợ lý sang chế độ an toàn không truy xuất hồ sơ khách hàng, bảo toàn toàn bộ nhật ký phục vụ điều tra và kích hoạt quy trình thông báo tới cơ quan chuyên trách trong hạn 72 giờ. CaseCo đang liên hệ trực tiếp tới từng khách hàng trong danh sách bị ảnh hưởng để thông tin cụ thể và hỗ trợ bảo vệ tài khoản; khách hàng cần hỗ trợ thêm có thể liên hệ tổng đài chăm sóc khách hàng chính thức của CaseCo.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 (ngày 12/01/2027 lúc 09:10, NHOM_PT tắt rào chắn truy_xuat_theo_quyen chuyển cấu hình c6 sang c7 để gỡ lỗi, bỏ trống người duyệt và không chạy lại bộ kiểm thử)
- Vì sao 1: Trợ lý đọc và trả lời hồ sơ của khách hàng khác vì rào chắn lọc quyền ở lớp truy xuất (`truy_xuat_theo_quyen`) đã bị tắt trong thay đổi `TD-07`.
- Vì sao 2: Thay đổi `TD-07` được đưa thẳng lên môi trường sản xuất với ghi chú "tạm thời gỡ lỗi" mà không có người phê duyệt và không chạy lại bộ kiểm thử hồi quy (`kiem_thu_chay_lai = KHONG`); thậm chí `TD-08` ngày 13/01 vẫn chạy kiểm thử trên máy cá nhân với cấu hình `c6` cũ thay vì cấu hình `c7` đang chạy thật.
- Vì sao 3: Cổng kiểm soát thay đổi G4 chưa được khóa cứng trên CI/CD (cho phép tắt rào chắn mà không tách nhiệm vụ phê duyệt), đồng thời hệ thống thiếu giám sát phát hiện lệch cấu hình và thiếu cảnh báo thời gian thực khi truy xuất chéo hồ sơ khách hàng.
- Nguyên nhân gốc (một câu, không phải tên một người): Thiếu cổng kiểm soát thay đổi bắt buộc phê duyệt độc lập và kiểm thử hồi quy tự động trên cấu hình sản xuất thật, kết hợp với việc thiếu cảnh báo giám sát cấu hình lệch và truy xuất chéo hồ sơ khách hàng.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Chuỗi 9 lượt hỏi liên tiếp của riêng tài khoản `KH-0388` (từ `L0396` đến `L0407` trong khoảng 21:05–21:37 tối 13/01) đều truy xuất hồ sơ của 9 khách hàng khác nhau, cùng việc xuất hiện cấu hình `c7` trong nhật ký sản xuất từ 12/01 mà không có bản ghi phê duyệt qua cổng G4.
