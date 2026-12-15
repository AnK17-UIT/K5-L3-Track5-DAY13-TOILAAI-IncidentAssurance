# Sơ đồ governance của CaseCo · Nhóm Tập Đoàn Ba Chân

> Dựa trên [hồ sơ CaseCo](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/ec0f7e19d0cc0a9f708df4a6a36978eb4a45e155/docs/handouts/01-ho-so-caseco.md), [handout 04](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/ec0f7e19d0cc0a9f708df4a6a36978eb4a45e155/docs/handouts/04-tang-quyet-dinh-va-leo-thang.md) và hai biên bản 0002, 0003. Mọi số liệu về CaseCo là giả lập.

## Bốn tầng ra quyết định

| Tầng | Ai ký (một chức danh) | Thành phần | Ký những gì | Nhịp |
|---|---|---|---|---|
| Steward | Steward của bảng dữ liệu | Steward; Data Engineering thực thi | Định nghĩa, quy tắc chất lượng, trong khuôn khổ tiêu chuẩn đã duyệt | Hằng tuần |
| Owner | Chức danh nghiệp vụ giữ bảng (bảng chuyến đi: Trưởng khối Vận hành) | Owner; hỏi ý kiến steward, DPO khi cần | Ai được dùng dữ liệu của mình, cho việc gì | Khi có việc |
| Hội đồng dữ liệu | Chủ tịch hội đồng (Trưởng văn phòng governance) | Trưởng các khối, Steward, DPO, Trưởng Data Engineering | Chính sách, chia sẻ ra ngoài, phân xử giữa các owner | 2 tuần một lần |
| Ban chỉ đạo | Tổng giám đốc | Ban điều hành | Ưu tiên, ngân sách, tranh chấp còn lại | Hằng quý |

- **Văn phòng governance** (2 người) soạn chương trình họp, giữ sổ quyết định, theo dõi thực hiện. Không phải một tầng ký.
- **Hội đồng không phải A.** Chủ tịch ký; thành viên là C.
- **DPO** tư vấn về luật (C), không ký thay owner hay chủ tịch. **Data Engineering** là custodian (R), không bao giờ là A.

## Bốn tín hiệu leo thang

Có ít nhất một tín hiệu thì quyết định lên tầng trên; không có tín hiệu nào thì tầng dưới quyết và ghi sổ.

1. Chạm hơn một owner.
2. Dữ liệu rời công ty.
3. Rủi ro pháp lý (Luật 91/2025/QH15).
4. Cần ngân sách hoặc đổi ưu tiên.

Ví dụ đã áp dụng: Phần A (SMS trong công ty, một owner, không ngân sách) ở tầng owner, xem [0002](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/ec0f7e19d0cc0a9f708df4a6a36978eb4a45e155/capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md). Phần B (dữ liệu rời công ty, rủi ro pháp lý) ở tầng hội đồng, xem [0003](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/ec0f7e19d0cc0a9f708df4a6a36978eb4a45e155/capstone/quyet-dinh/0003-chia-se-doi-tac-bao-hiem.md).

Bất đồng chưa chốt sau hai phiên hội đồng thì lên ban chỉ đạo.

## Mô hình vận hành: liên bang

Trung tâm (văn phòng governance và hội đồng) đặt chính sách, tiêu chuẩn và sổ quyết định. Owner và steward ngồi ở các khối và quyết trong khuôn khổ đó.

**Lý do từ hồ sơ CaseCo:**
- Công ty có 350 nhân sự, 4 khối, nhưng Data Engineering chỉ 8 người và văn phòng governance chỉ 2 người. Mô hình tập trung sẽ dồn mọi quyết định về một đội nhỏ và biến họ thành cổ chai, hoặc thành owner thay nghiệp vụ.
- Phiên MKT-07 cho thấy rủi ro của mô hình phi tập trung: Marketing muốn dùng dữ liệu mà Vận hành giữ, mỗi khối có lợi ích riêng (Marketing muốn tăng trưởng, Vận hành đang chịu 40 khiếu nại mỗi tháng). Cần một nơi trung tâm phân xử và ban hành quy tắc chung.
- Chưa có catalog, chưa có bộ chính sách: chưa đủ nền tảng cho data mesh, vì làm khi các khối chưa sẵn sàng sẽ thành phi tập trung.

**Ranh giới trung tâm và khối (cần viết ra):**
- Trung tâm: chính sách, tiêu chuẩn, chia sẻ ra ngoài, phân xử giữa các owner.
- Khối: owner quyết ai dùng dữ liệu của mình trong công ty; steward quyết định nghĩa và quy tắc chất lượng.

**Việc chưa làm:** quy chế bốn tầng vẫn là dự thảo, chưa được ban chỉ đạo ban hành.
