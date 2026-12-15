# RACI của CaseCo · Nhóm Tập Đoàn Ba Chân

R người làm · A người ký, **đúng một** mỗi dòng · C hỏi ý kiến trước · I báo sau · để trống nếu không liên quan.

TGĐ tổng giám đốc · CT HĐ chủ tịch hội đồng dữ liệu · TK VH, TK TC trưởng khối Vận hành, Tài chính · MKT trưởng Marketing · Steward steward dữ liệu chuyến đi · DE trưởng Data Engineering (custodian, không bao giờ là A).

Sáu dòng đầu chép từ [`ngay-02/lab-hoi-dong.md`](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/ec0f7e19d0cc0a9f708df4a6a36978eb4a45e155/ngay-02/lab-hoi-dong.md). Các dòng sau là quyết định nhóm tự tìm trong hồ sơ CaseCo.

| Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
|---|---|---|---|---|---|---|---|---|
| Đổi hệ số cước theo tuyến | | C | A | C | I | C | | R |
| Đổi đơn vị tiền hoặc cách tổng hợp doanh thu | I | A | C | C | C | R | | R |
| Dùng số điện thoại hành khách cho SMS khuyến mãi | | C | A | | R | C | C | R |
| Chia sẻ dữ liệu chuyến đi cho đối tác ngoài | I | A | C | | C | C | C | R |
| Mua công cụ catalog 2 tỷ đồng/năm | A | R | I | C | I | C | I | C |
| Chuẩn hoá số điện thoại sai định dạng về E.164 | | | I | | | A | | R |
| Quy tắc ai ở chăm sóc khách hàng được xem chuyến đi, khi nào | | I | A | | | C | C | R |
| Tắt hệ thống giám sát truy cập dữ liệu trong 6 tháng để giảm chi phí | A | R | C | C | | I | C | R |

## Lý do chọn A cho hai dòng tự tìm

- **Quy tắc chăm sóc khách hàng xem chuyến đi:** ai được dùng dữ liệu của mình và cho việc gì là việc của owner. Dữ liệu chuyến đi chỉ có một owner (Trưởng khối Vận hành), chăm sóc khách hàng là bên dùng, không phải owner thứ hai. Dữ liệu không rời công ty và không cần ngân sách. Rủi ro pháp lý có nhưng xử lý trong quyền owner: DPO và Steward là C. Data Engineering là R (cấp quyền truy cập theo quy tắc), không phải A. Chủ tịch hội đồng là I vì cần biết để ghi sổ quyết định. Bài học từ ca Uber: nhân viên xem được dữ liệu chuyến đi mà không có quy tắc và người ký.
- **Tắt hệ thống giám sát truy cập:** có hai tín hiệu leo thang. Một là đổi ưu tiên (đánh đổi chi phí lấy kiểm soát an ninh), hai là rủi ro pháp lý và an ninh vì mất khả năng phát hiện truy cập trái phép. Không owner nào tự quyết được, nên lên ban chỉ đạo, Tổng giám đốc ký. Data Engineering là người xin nên là R, không bao giờ là A. Chủ tịch hội đồng là R: chủ trì đánh giá rủi ro, lập tờ trình. Tài chính (chi phí), DPO và Trưởng khối Vận hành (owner chịu rủi ro) là C. Bài học từ ca Equifax: thiết bị giám sát tắt 19 tháng và kẻ tấn công ở trong hệ thống 76 ngày.
