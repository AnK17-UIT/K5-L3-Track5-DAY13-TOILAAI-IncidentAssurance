# DPIA · FaceCheck và SafeScore · Bản nháp Ngày 6

## 1 · Mô tả

CaseCo đề xuất xác minh người mở ca và phát hiện lái xe nguy hiểm sau 41 vụ cho mượn tài khoản và 3 khiếu nại trong quý 3/2026. CaseCo quyết định mục đích xử lý. FaceCheck Pte. Ltd. nhận ảnh để so khớp. Cần xác nhận đơn vị sao lưu, đơn vị vận hành SDK, ngày triển khai và số tài xế mở ca trong phạm vi thí điểm. Số vụ việc chưa cho biết số người chịu tác động.

## 2 · Mục đích, loại dữ liệu và luồng

Đọc từng mục đích trong `muc-dich.csv`. Ứng dụng gửi ảnh mặt và ảnh căn cước tới FaceCheck ở Singapore. Kho tại TP.HCM nhận kết quả và lưu cả ảnh lẫn vector. Vector cho phép nhận diện lại tài xế. Ảnh căn cước chứa thông tin giấy tờ, GPS cho biết hành trình, còn danh sách ứng dụng tiết lộ hành vi sử dụng điện thoại. Máy xác định năm trường nhạy cảm: anh_cccd, anh_khuon_mat, danh_sach_ung_dung, toa_do_gps và vector_khuon_mat.

## 3 · Cần thiết và cân xứng

Thử xác minh khi đổi thiết bị hoặc có dấu hiệu mượn tài khoản, cho phép kiểm tra thủ công khi nhận diện sai. Kiểm tra giấy tờ khi đăng ký rồi dùng mã tham chiếu để tránh gửi lại ảnh căn cước đầu mỗi ca. Tắt thu vị trí ngoài chuyến. Thử tính số lần phanh gấp trên thiết bị và chỉ gửi số liệu tổng hợp, sau đó đo khả năng phát hiện sai trước khi quyết định tần suất lấy mẫu.

Tắt quyền đọc danh bạ và danh sách ứng dụng của SDK, kiểm tra lưu lượng sau khi tắt. Hai trường này không phục vụ mục đích nào trong đặc tả. Yêu cầu FaceCheck xóa ảnh sau đối soát và bỏ điều khoản dùng ảnh huấn luyện. Máy báo sáu trường thu thừa. Ngoài hai trường SDK, bỏ họ tên khỏi thông điệp xử lý và dùng mã tài xế; bỏ truyền GPS thô sau khi tính chỉ số tại thiết bị; thay ảnh căn cước gửi lặp bằng tham chiếu và bỏ lưu vector sau đối sánh. Thời hạn 90 ngày trong hợp đồng hiện tại cần được thương lượng lại.

## 4 · Chuyển ra nước ngoài

Có hai chặng đã xác định từ đặc tả: gửi ảnh sang API FaceCheck và sao lưu kho hằng đêm sang Singapore. Vị trí máy chủ của SDK còn chưa rõ. Chặn truyền tới SDK cho tới khi xác minh nơi lưu và bên nhận. CaseCo lập hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới, ghi nhận bên nhận, loại dữ liệu, mục đích, rủi ro, hợp đồng và biện pháp. Gửi cơ quan chuyên trách bảo vệ dữ liệu cá nhân thuộc Bộ Công an trong 60 ngày kể từ lần chuyển đầu tiên. Theo dõi riêng hồ sơ đánh giá tác động xử lý từ ngày bắt đầu xử lý.

## 5 · Quyền của tài xế

Trước khi mở ca, ứng dụng cần hiển thị trường thu, thời điểm bật cảm biến, bên nhận, thời hạn lưu và cách điểm ảnh hưởng đến cuốc, thưởng, kỷ luật. Mở ngay trong ứng dụng một mục khiếu nại điểm hoặc khóa nhầm. Nhân viên vận hành xem lại bằng chứng, ghi lý do và sửa cả quyết định xếp chuyến nếu điểm sai.

Đề xuất cho đợt thử: xóa ảnh xác minh trong 24 giờ sau đối soát, xóa vector sau phiên đối sánh, xóa GPS thô ngay khi tính xong chỉ số chuyến. Nếu có khiếu nại, tách riêng bằng chứng tối thiểu đến khi giải quyết xong. Kiểm tra việc xóa ở nhà cung cấp và áp lại lệnh xóa khi phục hồi bản sao.

Tiếp nhận rút đồng ý hoặc phản đối qua ứng dụng và tổng đài. Theo bảng hạn của lab, phản hồi trong 2 ngày làm việc và thực hiện trong 15 ngày, hoặc 20 ngày khi bên ngoài phải cùng thực hiện. Gửi yêu cầu tới FaceCheck và lấy xác nhận hoàn tất.

Nếu lộ ảnh, vector hoặc GPS, FaceCheck phải báo ngay cho CaseCo theo hợp đồng. CaseCo cô lập nguồn lộ, xác định người bị ảnh hưởng, báo tài xế trong 72 giờ kể từ khi phát hiện theo tình huống của lab, thông báo cơ quan chuyên trách bằng Mẫu 08 và lưu hồ sơ tối thiểu 5 năm sau khắc phục.

## 6 · Kết luận

**Kết luận:** DUNG (đề xuất cho cấu hình hiện tại).

Tạm dừng xếp chuyến, thưởng, kỷ luật dựa trên điểm và việc FaceCheck tái dùng ảnh khi chưa xác lập căn cứ riêng cho P3–P6. Hai lần không khớp có thể khóa nhầm tài khoản và làm tài xế mất thu nhập. Đề nghị chỉ xem xét thí điểm sau khi thử cơ chế rà soát thủ công, xác nhận SDK đã ngừng thu thừa, giới hạn vị trí trong chuyến và có cam kết xóa ảnh của bên nhận. R4 và R7 cùng còn 4 điểm: nhận diện sai vẫn có thể khóa tài khoản, còn tài xế có thể cảm thấy buộc phải đồng ý để có thu nhập. Trưởng khối Vận hành và Trưởng nhóm Quản lý tài xế chịu trách nhiệm trình ký sau khi Người phụ trách bảo vệ dữ liệu rà soát.
