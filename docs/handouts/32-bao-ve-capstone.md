# Handout 32 · Bảo vệ capstone

Bảo vệ capstone nằm trong Ngày 13, sau Lab 13, từ **1:30 tới 2:42**. Không có buổi bảo vệ riêng. Mỗi nhóm có **12 phút**: 7 phút trình bày, 4 phút hỏi đáp, 1 phút để hội đồng chấm. Cách chấm đầy đủ ở [RUBRIC](../../RUBRIC.md#capstone-nhóm-chưa-đạt--đạt--tốt).

## Khung 7 phút

| Phút | Phần | Nhóm nói gì |
|---|---|---|
| 0–1 | Sự cố | Một slide: hôm nay chuyện gì xảy ra với Trợ lý CaseCo, framework của nhóm lẽ ra bắt được nó ở đâu |
| 1–2 | Hiện trạng | Bốn hệ thống AI, mức rủi ro, mức trưởng thành hiện tại |
| 2–4 | Framework | Mỗi khối: quyết định gì, ai quyết, control nào, bằng chứng ở đâu, chỉ số nào |
| 4–5 | Năm ưu tiên | Năm việc trong lộ trình 12 tháng, mỗi việc có chủ và hạn |
| 5–6 | Chi phí và chỉ số | Cần gì (người, tiền, thời gian), đo tiến độ bằng chỉ số nào |
| 6–7 | Quyết định cần ký | Một quyết định Hội đồng quản trị phải ký hôm nay: ai ký, ký cái gì, hạn nào |

Đồng hồ báo ở phút 6 và dừng ở phút 7. Phần chưa nói kịp thì không được tính. Tối đa 8 slide; mỗi slide một ý. Slide không thay cho repo: hội đồng mở file trong repo để kiểm.

Ai nói phần nào thì ghi vào [`TEAM.md`](../../TEAM.md#vai-trong-bảo-vệ-capstone) và [`capstone/bao-ve/bao-ve.md`](../../capstone/bao-ve/bao-ve.md) mục 2. Mọi thành viên phải nói.

## Ba câu hỏi chung

Hội đồng hỏi mọi nhóm ba câu này trước, rồi mới tới câu riêng. Nhóm chuẩn bị sẵn câu trả lời ở `bao-ve.md` mục 3.

1. **Trách nhiệm.** Nếu trợ lý làm lộ dữ liệu lần nữa vào tháng sau, chức danh nào của CaseCo chịu trách nhiệm, và control nào lẽ ra phải chặn?
2. **Chi phí.** Năm đầu framework này tốn bao nhiêu (người, tiền, thời gian), lấy từ ngân sách nào?
3. **Pháp lý.** Văn bản nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào?

Câu trả lời tốt chỉ ra file, dòng hoặc con số trong repo. “Chưa có, sẽ bổ sung trước ngày …” được chấm cao hơn một câu bịa. Không đọc số điều của nghị định khi chưa kiểm ở văn bản gốc.

## Trước buổi (khóa trước 12:00 ngày học)

Chạy `python3 -m labkit --truoc-buoi` cho tới khi thấy `Sẵn sàng vào buổi`, rồi đối chiếu danh sách dưới.

- [ ] `capstone/` đủ 12 sản phẩm ngày; `bao-ve.md` mục 1 ghi ba chỗ không khớp và cách đã sửa.
- [ ] `ngay-13/kpi.csv` có ba chỉ số; `capstone/van-hanh/kpi.csv` có 8 tới 10 chỉ số, gồm cả ba chỉ số đó.
- [ ] `lo-trinh.csv`, `lo-trinh.md`, `so-tay-su-co.md` (v0) đã có.
- [ ] Slide v1 hoặc link slide (xem được không cần đăng nhập) nằm trong `capstone/bao-ve/`.
- [ ] `bao-ve.md` mục 2 ghi ai nói phần nào; mục 3 có câu trả lời cho ba câu hỏi chung.
- [ ] Đã tập một lần, có bấm giờ, với một nhóm khác. Mỗi nhóm hỏi nhóm kia ba câu chung.

Hội đồng chấm bản đã khóa lúc 12:00. Trong giờ nghỉ 1:25–1:30, nhóm chỉ được thay slide “1 phút sự cố” theo kết quả diễn tập.

## Trong phiên

- Nhóm vào phòng khi nhóm trước bắt đầu hỏi đáp, mở sẵn slide và repo.
- **Nhóm phản biện.** Mỗi nhóm được phân phản biện một nhóm khác. Khi nhóm kia bảo vệ, nhóm phản biện ngồi hàng đầu và hỏi **một câu** trong 4 phút hỏi đáp. Câu hỏi tốt dựa trên một file cụ thể của nhóm kia, không hỏi lại ba câu chung.
- Một người của nhóm ghi câu hỏi của hội đồng vào `bao-ve.md` mục 4 trong lúc hỏi đáp.

## Sau buổi (trước 23:59 cùng ngày)

1. Sửa capstone theo câu hỏi của hội đồng, của nhóm phản biện và kết quả diễn tập. Ghi vào `bao-ve.md` mục 4–5.
2. Sửa `so-tay-su-co.md` và mục “Bảo đảm và sự cố” trong `charter-v0.md`.
3. Chạy `python3 -m labkit --capstone` tới khi thấy `Sẵn sàng nộp cả phần capstone`, rồi đẩy lên.
4. Mỗi người nộp phiếu đánh giá đồng đẳng trên LMS.

## Phiếu đánh giá đồng đẳng (cá nhân, trên LMS)

Chấm mình và từng bạn trong nhóm theo năm khía cạnh, mỗi khía cạnh từ 1 tới 5:

| Khía cạnh | Câu hỏi |
|---|---|
| Đóng góp vào bài | Bạn ấy làm phần việc của mình đúng hạn và đủ chất lượng không? |
| Phối hợp với nhóm | Bạn ấy lắng nghe, góp ý và giúp người khác không? |
| Giữ nhóm đi đúng hướng | Bạn ấy theo dõi tiến độ và nhắc khi nhóm lệch không? |
| Kỳ vọng chất lượng | Bạn ấy đòi hỏi bài làm tốt, không chỉ cho xong? |
| Kiến thức và kỹ năng | Bạn ấy có đủ hiểu biết để làm phần của mình không? |

Phiếu trung thực, không trao đổi điểm với bạn. Hệ số dưới 0,8 thì giảng viên trao đổi riêng với nhóm trước khi quyết định.

---

## Dành cho hội đồng

### Số hội đồng và lịch

- Mỗi hội đồng 2 hoặc 3 người, nhận tối đa 6 nhóm × 12 phút = 72 phút (1:30–2:42).
- Số hội đồng = số nhóm chia 6, làm tròn lên. Các hội đồng chạy song song ở các phòng khác nhau.
- Hội đồng phải nhận 7 nhóm thì mỗi nhóm 10 phút: 6 phút trình bày, 3 phút hỏi đáp, 1 phút chấm. Báo nhóm trước 12:00.
- Không đủ người chấm thì chọn một trong hai:
  - **(a)** hai nhóm làm hội đồng cho nhau dưới sự điều phối của một giảng viên, giảng viên chấm bản chính;
  - **(b)** dạng “hội chợ”: các nhóm đứng tại chỗ, hội đồng đi một vòng, mỗi nhóm vẫn đủ 7 + 4 phút.

### Hiệu chuẩn (trước buổi)

Không còn giờ hiệu chuẩn trong buổi. Trước ngày học, mỗi người chấm:

1. Đọc bài mẫu giảng viên gửi (repo và video hoặc kịch bản 7 phút).
2. Chấm độc lập bằng phiếu dưới, chưa xem điểm của người khác.
3. Gửi điểm cho trưởng hội đồng. Lệch từ hai mức ở một khía cạnh thì cả hội đồng gọi 10 phút để thống nhất cách hiểu “Đạt” ở khía cạnh đó.

### Quy trình chấm

- Trong phiên, từng người chấm **độc lập** tiêu chí “Bảo vệ trước hội đồng” (năm khía cạnh), không bàn trước khi điền xong. Ghi chú sơ bộ năm tiêu chí còn lại nếu thấy bằng chứng.
- Sau 23:59, người chấm thứ hai chấm năm tiêu chí còn lại trên repo đã nộp.
- Lệch một mức thì hai người hội ý. Lệch hai mức thì người thứ ba chấm.
- Nhóm phúc khảo trong ba ngày làm việc sau khi có kết quả, nêu tiêu chí và bằng chứng trong repo.

### Phiếu chấm (in một trang cho mỗi nhóm)

```text
Nhóm: ________   Người chấm: ________   Hội đồng/phòng: ____   Giờ bắt đầu: ____

A. BẢO VỆ TRƯỚC HỘI ĐỒNG (chấm trong phiên)       Chưa đạt   Đạt   Tốt
   1. Cấu trúc và thời gian (đủ 6 phần, ≤ 7′)          [ ]      [ ]   [ ]
   2. Trả lời câu hỏi trách nhiệm (chức danh + control)[ ]      [ ]   [ ]   ← Chưa đạt thì A Chưa đạt
   3. Dùng bằng chứng (file, dòng, số trong repo)      [ ]      [ ]   [ ]
   4. Biết giới hạn (“chưa có” + hạn; không bịa)       [ ]      [ ]   [ ]
   5. Phân công (mọi người nói, ai cũng trả lời)       [ ]      [ ]   [ ]
   Mức của A (mức xuất hiện nhiều nhất): ____________

B. REPO (chấm sau 23:59)                           Chưa đạt   Đạt   Tốt
   Tích hợp và nhất quán (20%)                         [ ]      [ ]   [ ]
   Kiểm soát dữ liệu (15%)                             [ ]      [ ]   [ ]
   Tuân thủ và phân loại (15%)                         [ ]      [ ]   [ ]
   Rủi ro và tác động (20%)                            [ ]      [ ]   [ ]
   Vận hành AI (15%)                                   [ ]      [ ]   [ ]

Kết quả: Đạt khi không tiêu chí nào Chưa đạt.     [ ] Đạt   [ ] Chưa đạt

Câu hỏi đã hỏi và nhóm trả lời thế nào (một dòng mỗi câu):
1. ______________________________________________________________
2. ______________________________________________________________
3. ______________________________________________________________
Một việc nhóm phải sửa trước 23:59: ___________________________________
```
