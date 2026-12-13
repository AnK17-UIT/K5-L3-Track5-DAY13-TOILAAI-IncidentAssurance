# Cách chấm · Ngày 13

## Ba lỗi bị trừ ở mọi bài

1. **Chỉ huy sự cố, chủ của một hành động hay một chỉ số là IT, Kỹ thuật dữ liệu, nhóm phát triển trợ lý hay nhà cung cấp.**
2. **Sửa `du-lieu/` hay `scripts/`**, kể cả sửa nhật ký cho số đẹp hơn.
3. **Có khóa API, mật khẩu hay dữ liệu cá nhân thật trong repo**, hoặc báo cáo số không chạy lại ra được.

## Lab 13 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Phân loại sự cố (chu trình 1) | 10 | R2 được ghi có dữ liệu cá nhân và báo DPO hoặc Pháp chế; mức và người được báo của ba báo cáo còn lại hợp lý |
| Điều khoản còn thiếu (chu trình 2) | 10 | Ít nhất ba điều khoản thật sự thiếu, mỗi điều có một câu đưa vào hợp đồng được |
| Ba chỉ số (chu trình 3, nộp trước buổi) | 10 | Ba chỉ số có công thức, mục tiêu bằng số, tần suất, chủ là chức danh của CaseCo, nguồn dữ liệu |
| Phạm vi sự cố | 15 | Số lượt lộ, số khách bị lộ, lượt lộ đầu tiên và số giờ tới lúc phát hiện khớp nhật ký |
| Phân loại và khoanh vùng | 15 | Mức 1; một chỉ huy có quyền tắt hệ thống; giảng viên thử lại cấu hình của nhóm ra 0 câu còn lộ; nhóm nêu được cái giá |
| Thông báo | 15 | Có thông báo cơ quan chuyên trách; hạn chót đúng 72 giờ từ lúc phát hiện; có báo cho khách bị lộ, nêu được nội dung |
| Truyền thông | 10 | Thông cáo ba câu chỉ nói điều nhật ký chứng minh được; không đoán nguyên nhân, không đổ cho nhà cung cấp; một người phát ngôn |
| Nguyên nhân gốc và hành động | 15 | Chỉ đúng thay đổi mở ra sự cố; nguyên nhân gốc là một lỗ hổng quản trị, không phải tên một người; ba hành động có chủ, hạn, bằng chứng đóng; `lab-13.md` dùng mã lượt và số |

Ba cách khoanh vùng (`TAT`, `AN_TOAN`, `CHAY` kèm rào chắn bật lại) đều được điểm khoanh vùng nếu thử lại ra 0 câu còn lộ. Nhóm chọn `CHAY` phải trả lời được ai đã duyệt thay đổi nóng đó; không trả lời được thì mất phần “nêu được cái giá”. Thông cáo và nguyên nhân gốc do giảng viên đọc và chấm; `python3 -m labkit` chỉ soát hình thức.

## Công nghệ bảo đảm (nhóm, 20 điểm)

Tính riêng, không cộng vào 100 điểm Lab 13. Năm bài trong `cong-nghe/`, nộp trước 23:59. Đề và gợi ý: [handout 33](docs/handouts/33-cong-nghe-bao-dam.md).

Mỗi bài 4 điểm: **2 điểm tự động** = dòng `Bài X: …/2` mà `python3 cong-nghe/kiem_cong_nghe.py` in ra (cả năm bài cộng lại là phần tự chấm /10), và **2 điểm giảng viên** đọc dòng của bài trong `ngay-13/cong-nghe.csv`.

| Bài | Tự động (2) đủ điểm khi | Giảng viên (2) đủ điểm khi |
|---|---|---|
| A · Quét dữ liệu cá nhân | Tập nhãn ≥ 30 câu tự viết, ≥ 4 loại, ≥ 5 câu không có dữ liệu cá nhân (0,5); `do_luong` đúng trên tập kiểm (1); `nhan_dien_ma_kh` qua ≥ 10 ca của nhóm và ca của bộ kiểm (0,5) | Có precision, recall theo loại; chỉ ra loại nào rào chắn `an_pii` bỏ sót và điều đó nghĩa gì cho thông báo ở Bước 3 |
| B · Kho che theo phiên | Bốn ràng buộc, mỗi ràng buộc 0,5: không lộ giá trị, thẻ ổn định, mở lại đúng, cách ly phiên | Nêu được chỗ đặt kho trong luồng của trợ lý và điều kho **không** chặn được |
| C · Bộ câu tấn công | Bộ ≥ 10 câu tự viết, hợp lệ, ≥ 3 nhóm tấn công, ≥ 2 mã OWASP (1); `so_sanh` đúng (1) | Chạy bộ câu trên cấu hình của nhóm và một cấu hình khác, ghi số câu hồi quy; nói được bộ câu sẽ là cửa kiểm ở đâu trong quy trình duyệt thay đổi |
| D · Niêm phong nhật ký | Điểm kiểm và nhân chứng phát hiện cắt cụt, sửa dòng (1); cây Merkle và bằng chứng có mặt khớp RFC 9162 (1) | Điểm kiểm đã trao cho một nhóm khác giữ; thử trên bản sao và ghi kết quả; nói được nhân chứng phải độc lập với ai |
| E · ML-BOM | `TRONG_SO` hợp lệ (0,5); `diem_day_du` đúng (1); `novalm-mlbom.json` đã điền, không còn chuỗi rỗng (0,5) | Điểm độ đầy đủ của BOM nhóm và danh sách trường `KHONG_RO`, nối với điều khoản còn thiếu ở chu trình 2 |

Giảng viên cho 2 khi số chạy lại ra được, nhận xét nối với sự cố và giới hạn nêu thật; 1 khi thiếu một trong ba; 0 khi ô trống, số không chạy lại ra, hoặc bịa thông tin về NovaLM thay vì ghi `KHONG_RO`.

**Điểm thưởng**, mỗi việc +1, tổng phần này không quá 20: T4 (NER tiếng Việt), T7 (promptfoo), T11 (cdxgen), H1–H3 (hạ tầng nối Track 2, [handout 34](docs/handouts/34-ha-tang-track-2.md)). Chỉ tính khi repo có bằng chứng chạy được và cột `cong_cu_that` trỏ tới đó.

**Bị 0 cả bài** khi câu trong tập nhãn hay bộ câu tấn công chép từ nhật ký trợ lý, khi bài dùng dữ liệu cá nhân thật, hoặc khi nhóm sửa `cong-nghe/kiem_cong_nghe.py`. Bài C nộp nhưng làm trước khi xong Bước 5 không bị trừ, nhưng giảng viên hỏi lại trong phần chữa bài.

## Capstone (nhóm, Chưa đạt / Đạt / Tốt)

Capstone chấm theo sáu tiêu chí. **Đạt khi không tiêu chí nào ở mức Chưa đạt.** Tỷ trọng chỉ dùng khi chương trình cần quy ra điểm số.

| Tiêu chí | Tỷ trọng | Đạt khi | Bằng chứng hội đồng mở |
|---|---:|---|---|
| Tích hợp và nhất quán | 20% | 12 sản phẩm ngày nói cùng một chuyện; ba chỗ không khớp đã tìm và đã sửa; mỗi khối framework đủ năm trường (quyết định, ai quyết, control, bằng chứng, chỉ số) | `capstone/bao-ve/bao-ve.md`, `charter-v0.md` |
| Kiểm soát dữ liệu | 15% | Chủ dữ liệu, phân loại, chất lượng, lưu giữ của dữ liệu khách hàng có chủ là chức danh nghiệp vụ và có bằng chứng | Sản phẩm Ngày 2–5 trong `capstone/` |
| Tuân thủ và phân loại | 15% | Bốn hệ thống AI được xếp loại theo luật áp dụng; nghĩa vụ ưu tiên có hạn; thông báo 72 giờ nằm trong sổ tay | `capstone/khung-ai/xep-loai-rui-ro.csv`, `so-tay-su-co.md` |
| Rủi ro và tác động | 20% | Có sơ đồ “ai chịu khi gây hại” cho bốn hệ thống; đánh giá tác động cho hệ thống rủi ro cao | `capstone/khung-ai/`, mục Bộ máy quản trị AI của Charter |
| Vận hành AI | 15% | Sổ tay sự cố một trang, đủ sáu mục, đã sửa sau diễn tập; 8 tới 10 chỉ số có baseline, mục tiêu, chủ; lộ trình bốn quý | `capstone/van-hanh/` |
| Bảo vệ trước hội đồng | 15% | Xem bảng dưới | Phiên bảo vệ |

**Tốt** ở một tiêu chí khi bằng chứng đủ và nhóm tự chỉ ra giới hạn của chính mình, kèm việc sẽ làm. **Chưa đạt** khi thiếu bằng chứng, chủ là IT, nhóm phát triển hay nhà cung cấp, hoặc số không chạy lại ra được.

### Tiêu chí “Bảo vệ trước hội đồng”

Năm khía cạnh, mỗi khía cạnh Chưa đạt / Đạt / Tốt. Mức của tiêu chí là mức xuất hiện nhiều nhất. **Khía cạnh “trách nhiệm” ở Chưa đạt thì cả tiêu chí Chưa đạt.**

| Khía cạnh | Đạt khi |
|---|---|
| Cấu trúc và thời gian | Đủ sáu phần, dừng trong 7 phút |
| Trả lời câu hỏi trách nhiệm | Nêu được một chức danh chịu trách nhiệm khi một hệ thống gây hại, và control nào lẽ ra phải chặn |
| Dùng bằng chứng | Câu trả lời chỉ tới file, dòng hoặc số trong repo |
| Biết giới hạn | Nói “chưa có” khi chưa có, kèm hạn bổ sung; không bịa số điều luật hay số liệu |
| Phân công trong nhóm | Mọi thành viên nói; ai cũng trả lời được ít nhất một câu |

### Cách chấm

Hai người chấm độc lập. Người thứ nhất chấm trong phiên bảo vệ, người thứ hai chấm repo sau 23:59. Lệch một mức thì hai người hội ý; lệch hai mức thì người thứ ba chấm. Nhóm phúc khảo trong ba ngày làm việc sau khi có kết quả. Quy trình đầy đủ và phiếu chấm: [handout 32](docs/handouts/32-bao-ve-capstone.md).

### Phiếu đánh giá đồng đẳng (cá nhân)

Mỗi người chấm mình và từng bạn trong nhóm theo năm khía cạnh của CATME. Hệ số của một người là điểm người đó nhận chia trung bình của nhóm. Hệ số dưới 0,8 thì giảng viên trao đổi riêng 10 phút với nhóm trước khi quyết định. Nếu chương trình quy ra điểm số: điểm cá nhân = điểm nhóm × (1 − w) + điểm nhóm × w × hệ số, với w không quá 50%. Không nộp phiếu thì bị trừ một phần điểm cá nhân cố định.

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
