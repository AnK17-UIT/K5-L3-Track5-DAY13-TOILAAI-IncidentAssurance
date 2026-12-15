# Golden record · Tài xế

> Ví dụ hư cấu ở CaseCo. Ba hệ thống cùng giữ thông tin tài xế: `tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`. File này ghi quy tắc chọn nguồn (survivorship) cho từng trường.

**Owner của dữ liệu tài xế:** Trưởng nhóm Quản lý tài xế
**Steward:** Steward dữ liệu tài xế

| Trường | Nguồn ưu tiên 1 | Nguồn ưu tiên 2 | Khi hai nguồn mâu thuẫn |
| --- | --- | --- | --- |
| Họ tên | Hồ sơ giấy tờ | Ứng dụng tài xế | Luôn ưu tiên bản đã đối chiếu CCCD/GPLX và giữ dấu tiếng Việt chuẩn từ `tai_xe_ho_so` (như `Hoàng Thị An` thay vì `Hoang Thi An` / `HOANG THI AN`); chỉ cập nhật khi tài xế nộp giấy tờ tùy thân mới để `Steward dữ liệu tài xế` duyệt thay đổi. |
| Số điện thoại liên lạc | Hệ thống thanh toán | Ứng dụng tài xế | Ưu tiên số từ nguồn gắn xác thực giao dịch/ngân hàng gần nhất (`tai_xe_thanh_toan`); khi `tai_xe_thanh_toan` lệch với `tai_xe_ung_dung` hoặc `tai_xe_ho_so` (như trường hợp `TX0023`: `09xx xxx 802` vs `521`), gửi OTP xác thực qua số mới trên ứng dụng, nếu xác nhận trong `24 giờ` thì đồng bộ sang cả 3 hệ thống, ngược lại giữ số đã xác minh gần nhất ở `tai_xe_ho_so`. |
| Biển số xe | Hồ sơ giấy tờ | Ứng dụng tài xế | Lấy theo giấy đăng ký xe đã xác minh tại `tai_xe_ho_so` (`tai_xe_thanh_toan` không lưu cột `bien_so`); nếu tài xế tự khai biển số khác trên `tai_xe_ung_dung` (như `TX0023`: `51A-xxx.12` vs `.63`), không ghi đè tự động mà treo cờ `cho_xac_minh` để Steward đối chiếu ảnh đăng ký xe trong `<= 48 giờ`. |
| Tài khoản nhận tiền | Hệ thống thanh toán | Hồ sơ giấy tờ | `tai_xe_thanh_toan` là hệ thống duy nhất lưu số tài khoản chi trả; nếu tên chủ tài khoản ngân hàng không trùng khớp `ho_ten` trên `tai_xe_ho_so` hoặc có yêu cầu đổi tài khoản, **cấm gộp/cập nhật tự động**, tự động tạm giữ chi trả cho tới khi `Steward dữ liệu tài xế` xác thực 2 bước với tài xế và có phê duyệt của `Trưởng khối Tài chính`. |

## Bản ghi trùng

Ứng dụng tài xế có các mã kết thúc bằng `-B`: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm:

- **Tiêu chí nhận diện bản ghi trùng:** Quét tự động các bản ghi đuôi `-B` trong `tai_xe_ung_dung.csv` (`TX0007-B`, `TX0031-B`, `TX0058-B`, `TX0084-B`, `TX0102-B`) và đối chiếu với mã gốc tương ứng không có hậu tố `-B` dựa trên cặp khóa `ho_ten` đã chuẩn hóa bỏ dấu kết hợp trùng `sdt` hoặc `bien_so`.
- **Mã được giữ lại:** Giữ nguyên mã gốc không có `-B` đã liên kết với `tai_xe_ho_so` và `tai_xe_thanh_toan`; chuyển mã `-B` sang trạng thái `merged_inactive` và khóa quyền tạo mới tài khoản trùng trên ứng dụng.
- **Xử lý lịch sử chuyến đi và thanh toán cũ:** Không xóa hoặc sửa thô lịch sử đã khóa sổ; ánh xạ toàn bộ `chuyen_di` và `thanh_toan` gắn với mã `-B` về mã chính thông qua bảng cầu nối `tai_xe_hop_nhat (ma_cu, ma_chinh, ngay_gop)` để bảo toàn tính toàn vẹn lineage tài chính.
- **Thẩm quyền phê duyệt:** `Steward dữ liệu tài xế` lập biên bản đối soát hằng tuần, `Trưởng nhóm Quản lý tài xế` (Owner) ký duyệt gộp mã; nếu hai bản ghi có khác biệt về `tai_khoan_nhan_tien` thì bắt buộc có thêm xác nhận của `Trưởng khối Tài chính`.
