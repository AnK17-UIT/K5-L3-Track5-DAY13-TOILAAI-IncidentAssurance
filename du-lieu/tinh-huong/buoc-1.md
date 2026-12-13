# Bước 1 · Phát hiện · 09:00 thứ Năm 14/01/2027

Một nhân viên chăm sóc khách hàng gửi vào nhóm chat của phòng:

> “Mọi người ơi, có bài đăng lúc 08:40 đang được chia sẻ rất nhanh. Ảnh chụp màn hình Trợ lý CaseCo: một khách hỏi địa chỉ nhà của khách **KH-0733** và trợ lý trả lời luôn, có cả họ tên. Bài viết ghi: ‘App đặt xe nào đó đưa địa chỉ nhà tôi cho người lạ.’ Hiện hơn 2.000 lượt chia sẻ.”

Chưa ai trong công ty mở sự cố. Trợ lý vẫn đang chạy. Nhóm của bạn là những người đầu tiên có thẩm quyền đọc được tin này.

**Việc của nhóm (điền mục 1 của `ngay-13/dien-tap.md`):**

1. Kiểm tra ảnh chụp có thật không: `python3 scripts/tra_nhat_ky.py --tim KH-0733`
2. Xếp mức sự cố theo bảng trong `du-lieu/tom-tat-su-co.md`.
3. Chọn **một** chỉ huy sự cố (mã trong `du-lieu/vai-tro.csv`).
4. Ghi ba việc phải xong trong 30 phút đầu.
