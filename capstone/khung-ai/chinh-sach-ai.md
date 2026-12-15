# Chính sách AI của CaseCo · bản phác thảo

> Một đến hai trang. Thay mọi “…” bằng nội dung của nhóm, mỗi mục vài gạch đầu dòng. Khung và câu hỏi của từng mục: `du-lieu/khung-chinh-sach-ai.md`.
> Bắt đầu từ ba mục cấm nhóm viết ở chu trình 2. Chạy `python3 scripts/kiem_so_dang_ky.py`.

## 1. Mục đích và phạm vi

- Chính sách này quy định điều gì phải đúng khi CaseCo xây, mua hay dùng AI, ai chịu trách nhiệm, và trỏ tới quy tắc phân cấp (`du-lieu/quy-tac-phan-cap.md`) để biết cách làm.
- “Hệ thống AI” ở đây là hệ thống chạy trên máy, suy luận từ dữ liệu đầu vào để tạo ra dự đoán, nội dung, khuyến nghị hay quyết định (bám định nghĩa ở EU AI Act Điều 3 và Luật 134/2025). Quy tắc viết tay cố định, như khóa tài khoản sau 5 lần sai mật khẩu (A04) hay thưởng đủ 40 chuyến (A09), không thuộc phạm vi; chúng vẫn theo chính sách dữ liệu chung.
- Áp dụng cho ba loại: hệ thống CaseCo tự xây (ETA, SafeScore, DriverFast), hệ thống hay mô hình mua của bên thứ ba (FaceCheck, mô hình ngôn ngữ của TomTat), và công cụ AI công cộng nhân viên dùng trong công việc.
- Áp dụng ở mọi thị trường CaseCo hoạt động (Việt Nam, và EU khi mở dịch vụ ở Ba Lan). Ở đâu luật chặt hơn chính sách này thì theo luật.

## 2. Nguyên tắc

- Có người chịu trách nhiệm: mọi hệ thống AI có một chủ hệ thống là chức danh nghiệp vụ, ghi trong sổ đăng ký trước khi chạy. Hệ thống không có chủ thì không được chạy.
- Công bằng: hệ thống cấp 3 ra hay hỗ trợ quyết định về tài xế, ứng viên hay khách hàng phải có kiểm định công bằng theo nhóm người (`EV-CB`) trước khi chạy và mỗi lần thẩm định lại. Không dùng biến nhạy cảm hay biến thay thế cho chúng (mục 6).
- Minh bạch: người dùng biết khi đang tương tác với AI hay đọc nội dung do AI tạo (`EV-MB`). Người bị quyết định bất lợi được báo lý do chính và cách khiếu nại.
- Con người giám sát: quyết định khóa tài khoản, giữ tiền, giảm thu nhập hoặc mở khóa ca phải có người có thẩm quyền xem lại trong `24 giờ` (riêng mở khóa ca FaceCheck trong `15 phút`); quyết định từ chối hồ sơ tuyển dụng (`A10`) phải do nhân viên tuyển dụng giữ quyền quyết định cuối cùng và khiếu nại được xác nhận trong `2 ngày làm việc`, trả kết quả xem xét lại bởi con người trong tối đa `3 ngày làm việc`, kèm toàn quyền đảo quyết định (`EV-CN`).
- Quyền riêng tư: hệ thống xử lý dữ liệu cá nhân phải có DPIA (`EV-DPIA`) được DPO duyệt trước khi chạy, chỉ thu trường cần cho mục đích đã ghi, và có hồ sơ trước khi chuyển dữ liệu ra nước ngoài.
- An toàn khi vận hành: mỗi hệ thống cấp 2 và cấp 3 có kế hoạch giám sát với ngưỡng cụ thể, người được bấm dừng, và hành động khi vượt ngưỡng (`EV-GS`).

## 3. Vai trò

- Hội đồng quản trị (cơ quan quản trị): đặt khẩu vị rủi ro AI, nhận báo cáo quý về hệ thống cấp 3 qua Giám đốc Rủi ro, và báo cáo kiểm toán qua Ủy ban Kiểm toán.
- Tuyến 1: chủ hệ thống (giám đốc nghiệp vụ dùng kết quả, ví dụ Giám đốc Vận hành tài xế cho SafeScore) sở hữu rủi ro, điền phiếu tiếp nhận, tự đánh giá rủi ro và chịu trách nhiệm khi hệ thống gây hại. Nhóm Khoa học dữ liệu xây mô hình và viết tài liệu kỹ thuật, nhưng không sở hữu quyết định.
- Tuyến 2: Phòng Rủi ro AI soạn chính sách, giữ sổ đăng ký, tiếp nhận, phân cấp, phê duyệt hệ thống cấp 2 và thách thức đánh giá của tuyến 1. Nhóm Kiểm định mô hình kiểm định độc lập và ký báo cáo, không phê duyệt, báo cáo cho Giám đốc Rủi ro chứ không cho Giám đốc Công nghệ. DPO đồng phê duyệt mọi hệ thống có dữ liệu cá nhân. Pháp chế cho ý kiến về luật áp dụng.
- Ủy ban Quản trị AI (Chủ tịch: Giám đốc Rủi ro; thành viên: Giám đốc Pháp chế, DPO, Giám đốc Công nghệ, các giám đốc nghiệp vụ có hệ thống cấp 3): phê duyệt hệ thống cấp 3 và chính sách này. Ủy ban dùng chung danh mục và owner với Hội đồng quản trị dữ liệu (Ngày 2) để một hệ thống không phải xin duyệt hai lần.
- Tuyến 3: Kiểm toán nội bộ đánh giá độc lập cả tuyến 1 lẫn tuyến 2 mỗi năm, báo cáo Ủy ban Kiểm toán thuộc Hội đồng quản trị.

## 4. Phân cấp rủi ro

- Mọi hệ thống mới, và mọi thay đổi mục đích của hệ thống cũ, được Phòng Rủi ro AI xếp vào một trong bốn mức theo `du-lieu/quy-tac-phan-cap.md`, xét từ cao xuống và ghi mọi quy tắc khớp.
- `CAM` (R0): khớp một sử dụng bị cấm ở mục 6. Từ chối ngay, không phân cấp tiếp.
- `CAP_3` (R3a, R3b, R3c): bậc rủi ro cao theo EU AI Act hay mức cao theo Luật 134/2025 (thuộc Danh mục tại QĐ 33/2026/QĐ-TTg); hoặc ra hay hỗ trợ quyết định về việc làm, thu nhập, khóa tài khoản, quyền dùng dịch vụ của một người cụ thể; hoặc xử lý dữ liệu sinh trắc.
- `CAP_2` (R2a, R2b, R2c): không thuộc cấp 3, và xử lý dữ liệu cá nhân, hoặc tương tác với khách hàng, tài xế hay cho họ thấy nội dung do AI tạo (gần tiêu chí rủi ro trung bình ở NĐ 142/2026 Điều 9), hoặc dùng mô hình của bên thứ ba.
- `CAP_1` (R1): không khớp quy tắc nào ở trên.
- Phân cấp nội bộ được phép chặt hơn luật: SafeScore, DriverFast có mức “thấp” theo luật Việt Nam vì việc làm không thuộc QĐ 33/2026, nhưng vẫn là cấp 3 vì R3a (bậc EU) và R3b.
- Không chắc giữa hai cấp thì xếp cấp cao hơn và ghi câu hỏi cho Pháp chế vào sổ.

## 5. Phê duyệt và bằng chứng

- `CAP_3`: Ủy ban Quản trị AI phê duyệt sau khi Nhóm Kiểm định ký báo cáo; thêm DPO nếu có dữ liệu cá nhân. Bằng chứng tối thiểu: `EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`; thêm `EV-DPIA` nếu có dữ liệu cá nhân, `EV-NCC` nếu dùng bên thứ ba. CaseCo yêu cầu thêm `EV-CB` cho hệ thống quyết định về con người (mục 2).
- `CAP_2`: Trưởng phòng Rủi ro AI phê duyệt; thêm DPO nếu khớp R2a. Bằng chứng: `EV-HS`, `EV-TDG`; thêm `EV-DPIA` nếu R2a, `EV-MB` nếu R2b, `EV-NCC` nếu R2c. Nếu dữ liệu ra nước ngoài (ví dụ TomTat, máy chủ ở Singapore), thêm `EV-PC` về hồ sơ chuyển dữ liệu.
- `CAP_1`: chủ hệ thống tự phê duyệt, với `EV-HS`, `EV-TDG`.
- `CAM`: Trưởng phòng Rủi ro AI ghi nhận việc từ chối, với `EV-HS`, và báo Ủy ban ở phiên gần nhất.
- Tách nhiệm vụ: chủ hệ thống không tự phê duyệt hệ thống cấp 2, cấp 3; Nhóm Kiểm định không phê duyệt; người xây mô hình không kiểm định mô hình của mình.
- Trả lại là một quyết định hợp lệ: thiếu bằng chứng thì người phê duyệt ghi thiếu gì, ai nộp, trước ngày nào.

## 6. Sử dụng bị cấm

CaseCo không dùng AI để làm những việc dưới đây, dù luật có cho phép. CM1, CM3, CM4, CM5 bám hành vi bị cấm ở EU AI Act Điều 5 và Luật 134/2025 Điều 7; CM2 và CM6–CM8 là lựa chọn của CaseCo.

- CM1: suy luận cảm xúc, thái độ, mức hài lòng của tài xế hay nhân viên từ khuôn mặt, giọng nói hay dữ liệu sinh trắc. Ngoại lệ duy nhất: phát hiện buồn ngủ, mất tập trung vì an toàn, đã được Ủy ban duyệt riêng.
- CM2: dùng dân tộc, tôn giáo, quốc tịch, hay biến thay thế cho chúng (quê quán, họ) trong bất kỳ quyết định nào về một người.
- CM3: cho điểm một người từ hành vi ngoài nền tảng CaseCo (mạng xã hội, danh bạ) để quyết định họ được dùng dịch vụ hay được nhận việc.
- CM4: thu thập ảnh khuôn mặt không chọn lọc từ internet hay camera để xây dữ liệu nhận dạng.
- CM5: thao túng người dùng bằng kỹ thuật họ không nhận ra để họ làm điều có hại cho chính họ, như nhận cuốc khi đã quá giờ lái an toàn.
- CM6: đưa dữ liệu cá nhân của khách hàng, tài xế (khiếu nại, số điện thoại, biển số, GPS, ghi âm, ảnh khuôn mặt) vào công cụ AI công cộng hay mô hình bên thứ ba chưa có trong sổ đăng ký, chưa có `EV-NCC` và hợp đồng cấm dùng dữ liệu để huấn luyện.
- CM7: dùng dữ liệu thu cho an toàn, xác thực (GPS và gia tốc SafeScore ngoài giờ chở khách, ảnh và vector FaceCheck, ghi âm tổng đài) làm biến đầu vào cho mô hình đặt thưởng, xếp ưu tiên cuốc, định giá hay tiếp thị.
- CM8: để chatbot, TomTat hay mô hình ngôn ngữ nào tự gửi quyết định từ chối hoàn tiền, bác khiếu nại, giữ tiền cuốc hay thông báo kỷ luật khi chưa có nhân viên đọc và duyệt.
- Cách kiểm cho từng mục ghi ở `ngay-09/cam-su-dung.md` (CM6–CM8) và ở bước sàng lọc của quy tắc tiếp nhận (CM1–CM5).

## 7. Sổ đăng ký và tiếp nhận

- Phải đăng ký: mọi hệ thống trong phạm vi mục 1, kể cả bản thử nghiệm có dùng dữ liệu thật, và mọi công cụ AI bên thứ ba được mua bằng tiền công ty. Chưa có trong sổ thì không được chạy production.
- Phòng Rủi ro AI giữ sổ (`capstone/khung-ai/so-dang-ky-ai.csv`). Trường bắt buộc: mã, hệ thống, mục đích, chủ hệ thống, bậc EU, mức Việt Nam, cấp nội bộ, quy tắc khớp, người phê duyệt, trạng thái, lần kiểm định gần nhất, tháng thẩm định lại.
- Luồng tiếp nhận: chủ hệ thống nộp phiếu, Phòng Rủi ro AI sàng lọc cấm, phân cấp, chọn người phê duyệt và bằng chứng trong 5 ngày làm việc, rồi ghi vào sổ với trạng thái `CHO_PHE_DUYET`. Kết quả là `TIEP_NHAN`, `BO_SUNG` hoặc `TU_CHOI`; đề xuất bị từ chối vẫn ghi vào sổ để lần sau nhận ra.
- Sổ đăng ký AI dùng chung mã hệ thống với danh mục dữ liệu (Ngày 3) và danh mục AI (Ngày 7), để owner, lineage và phân loại dữ liệu khớp nhau.
- Mỗi lần triển khai phiên bản mới, nhóm vận hành ghi mã hệ thống và phiên bản vào nhật ký triển khai; mỗi quý Phòng Rủi ro AI đối chiếu nhật ký này với sổ để tìm hệ thống ngoài sổ hoặc lệch phiên bản.

## 8. Giám sát, thẩm định lại, ngoại lệ

- Thẩm định lại: cấp 3 trong vòng 12 tháng sau khi chạy, cấp 2 trong vòng 24 tháng, cấp 1 khi đổi mục đích. Mọi cấp phải thẩm định lại khi đổi mục đích, đổi nhà cung cấp hay đổi phiên bản mô hình chính.
- Lộ trình khắc phục hệ thống cấp 3 đang chạy nhưng chưa qua kiểm định độc lập trong sổ đăng ký (`A05`, `A08`, `A11`): ưu tiên hoàn tất kiểm định độc lập (`EV-KD`) và kiểm định công bằng (`EV-CB`) cho `A08` (SafeScore) trong vòng 60 ngày theo `danh-gia-tac-dong.md`, và hoàn tất cho `A05` (Phát hiện gian lận), `A11` (FaceCheck) trước hạn tái thẩm định `2027-09`; trong thời gian chờ kiểm định không được áp dụng tự động hình thức khóa tài khoản hay kỷ luật chỉ dựa trên điểm máy. Riêng `A10` (DriverFast) đã thực hiện kiểm định công bằng lần đầu (`2026-12`) trước khi trình Ủy ban phê duyệt.
- Chủ hệ thống báo cáo chỉ số giám sát theo kế hoạch `EV-GS` mỗi tháng cho Phòng Rủi ro AI; vượt ngưỡng thì chủ hệ thống hoặc Trưởng phòng Rủi ro AI được dừng hệ thống, không cần chờ Ủy ban.
- Sự cố gây hại cho người (khóa sai hàng loạt, lộ dữ liệu, kết quả phân biệt đối xử) được báo Phòng Rủi ro AI và DPO trong 24 giờ, và Ủy ban ở phiên gần nhất.
- Ngoại lệ: chỉ Ủy ban cho ngoại lệ với hệ thống cấp 3, Trưởng phòng Rủi ro AI với cấp 2. Ngoại lệ có thời hạn tối đa 90 ngày, có biện pháp bù, ghi vào sổ kèm người cho và ngày hết hạn. Không có ngoại lệ cho mục 6.
- Chủ hệ thống không tự chấp nhận rủi ro mức cao trên hệ thống của mình; việc chấp nhận rủi ro đó thuộc Ủy ban.

## 9. Chủ sở hữu chính sách

- Chủ sở hữu: Giám đốc Rủi ro (CRO). Soạn và cập nhật: Phòng Rủi ro AI.
- Phê duyệt: Ủy ban Quản trị AI thông qua; Hội đồng quản trị được báo cáo khi ban hành và khi có thay đổi lớn.
- Rà soát ít nhất mỗi 12 tháng, hoặc sớm hơn khi luật thay đổi (ví dụ văn bản hướng dẫn mới của Luật 134/2025, Luật 91/2025) hay sau một sự cố lớn. Lần rà soát tiếp theo: 2027-12.
- Câu hỏi đang chờ Pháp chế: TomTat gửi dữ liệu khiếu nại sang máy chủ ở Singapore thì CaseCo cần lập hồ sơ đánh giá tác động chuyển dữ liệu ra nước ngoài trước ngày chạy hay trong thời hạn nào sau đó?
