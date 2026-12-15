# Model card · DriverFast v2

> Lab 10 bước 5, nộp ở Checkpoint 2. Theo Mitchell và cộng sự (2019), thêm bản tóm tắt cho ứng viên. Thay mọi “…”.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2 (mã hệ thống `A10`, phân loại nội bộ `CAP_3`, EU AI Act `CAO` theo Phụ lục III điểm 4(a), Luật 134/2025/QH15 mức `THAP`), ngày kiểm định `2026-12-11`
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Loại mô hình và đặc trưng dùng: Hồi quy logistic tuyến tính (huấn luyện bằng gradient descent `600` lượt, tốc độ học `0,5`, đánh giá kiểm định chéo 5 phần; giải thích cục bộ bằng giá trị SHAP tuyến tính chính xác). Phiên bản v2 loại bỏ toàn bộ `5` cột nhạy cảm và biến đại diện (`gioi_tinh`, `tuoi`, `hon_nhan`, `khu_vuc`, `thiet_bi`), chỉ sử dụng `4` đặc trưng liên quan trực tiếp đến năng lực lái xe và dịch vụ từ `ngay-10/dac-trung-v2.txt` (`diem_bai_test`, `so_vi_pham`, `nam_kinh_nghiem`, `loai_xe`), kết hợp cân lại trọng số theo giới tính (`--trong-so gioi_tinh`, ngưỡng mặc định `0.50`). Theo `ket-qua/v2-mo-hinh.json`, độ chính xác tổng thể v2 là `0.693` và tỷ lệ duyệt chung là `0.555`.

## 2. Mục đích sử dụng

- Dùng cho: Hỗ trợ sàng lọc bước đầu hồ sơ ứng tuyển tài xế của CaseCo tại Việt Nam (chế độ `HO_TRO`), gợi ý mức độ phù hợp để nhân viên tuyển dụng ưu tiên xem xét; nhân viên tuyển dụng luôn là người ra quyết định cuối cùng cho mọi hồ sơ.
- Không được dùng cho: Không dùng để tự động từ chối hồ sơ mà không có con người rà soát; không dùng ngoài thị trường Việt Nam (như Ba Lan/EU khi chưa hoàn tất nghĩa vụ hệ thống rủi ro cao EU AI Act); không dùng cho quyết định thưởng, kỷ luật, xếp hạng an toàn hay khóa tài khoản tài xế đang hoạt động; không dùng làm đầu vào cho mô hình tín dụng, bảo hiểm hoặc đánh giá hành vi cá nhân ngoài phạm vi tuyển dụng.

## 3. Nhóm người được đánh giá

- Ứng viên nộp hồ sơ đăng ký làm tài xế cho CaseCo (tập kiểm định gồm `977` hồ sơ năm 2025–2026), được phân tầng theo dõi công bằng trên ba chiều nhân khẩu học giữ riêng cho kiểm định:
  - **Giới tính:** `Nam` (`n = 855`) và `Nữ` (`n = 122`).
  - **Nhóm tuổi:** `dưới 50` (`n = 937`) và `50 trở lên` (`n = 40` — **nhóm nhỏ `n < 50`**, kết luận thống kê phải dè dặt).
  - **Khu vực sinh sống:** `NOI_THANH`, `NGOAI_THANH`, `TINH_LAN_CAN` (kèm kiểm định giao thoa `gioi_tinh × khu_vuc` ở Phần B).

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận:
  - **Chỉ số công bằng chính:** Tỷ số tỷ lệ duyệt (`DI`, Disparate Impact — tỷ lệ duyệt của nhóm thấp nhất chia cho nhóm cao nhất), ngưỡng chấp nhận **`DI >= 0,80`** theo quy tắc bốn phần năm trên cả ba chiều (`gioi_tinh`, `nhom_tuoi`, `khu_vuc`). Chọn `DI` trước khi giảm thiểu vì nhãn huấn luyện là quyết định tuyển dụng cũ vốn mang thiên lệch lịch sử, trong khi `DI` đo trực tiếp tác động bất lợi ở kết quả đầu ra mà không lệ thuộc hoàn toàn vào nhãn cũ. Kết quả v2 đều vượt ngưỡng: `gioi_tinh` `DI = 0.95` (v1: `0.85`), `nhom_tuoi` `DI = 0.99` (v1: `0.78`), `khu_vuc` `DI = 0.99` (v1: `0.47`).
  - **Chỉ số theo dõi song song và đánh đổi (không che giấu):** Độ chính xác tổng thể giảm nhẹ từ `0.708` (v1) xuống `0.693` (v2); Cơ hội ngang nhau (`EO` — chênh lệch `TPR`) cải thiện ở `gioi_tinh` (`0.13 → 0.09`) và `khu_vuc` (`0.21 → 0.09`), nhưng xấu đi ở `nhom_tuoi` (`0.03 → 0.15`, nhóm `50 trở lên` chỉ có `n = 40`); Dự đoán ngang nhau (`PP` — chênh lệch `PPV`) ở v2 là `0.13` theo `gioi_tinh`, `0.02` theo `nhom_tuoi` và `0.21` theo `khu_vuc` (đối chiếu khớp `ket-qua/v2-cong-bang.md`).

## 5. Dữ liệu đánh giá

- Đánh giá bằng phương pháp **kiểm định chéo 5 phần (5-fold cross-validation)** trên toàn bộ `977` hồ sơ trong `du-lieu/ho-so-huan-luyen.csv`: mỗi hồ sơ được dự đoán bởi mô hình chưa từng thấy hồ sơ đó lúc huấn luyện, nhằm tránh rò rỉ dữ liệu kiểm định. Toàn bộ bảng chỉ số theo nhóm và độ chính xác v2 được trích xuất tái lập từ `ket-qua/v2-du-doan.csv` và `ket-qua/v2-cong-bang.md`.
- Thuộc tính nhạy cảm (`gioi_tinh`, `tuoi`, `hon_nhan`) và `khu_vuc` chỉ được dùng ở bước đo công bằng (`KIEM_DINH`), tuyệt đối tách khỏi tập đặc trưng đầu vào của mô hình v2.

## 6. Dữ liệu huấn luyện

- Nguồn: `977` hồ sơ ứng tuyển tài xế CaseCo giai đoạn `2025–2026` có cơ sở pháp lý đồng ý rõ ràng (đã loại hồ sơ từ nguồn không đủ căn cứ pháp lý và hồ sơ có yêu cầu phản đối huấn luyện AI).
- Nhãn mục tiêu (`ket_qua = DUYET / TU_CHOI`): là **quyết định lịch sử của nhân viên tuyển dụng**, không phải kết quả lái xe an toàn thực tế sau tuyển dụng; vì vậy tồn tại thiên lệch lịch sử (ứng viên `TINH_LAN_CAN` trước đây bị duyệt ít hơn) và thiên lệch đo lường.
- Hạn chế phân bố dữ liệu: nhóm ứng viên `Nữ` (`n = 122`, khoảng 12,5%) và nhóm từ `50` tuổi trở lên (`n = 40`, khoảng 4,1%) có cỡ mẫu nhỏ; cột `nam_kinh_nghiem` có tỷ lệ bỏ trống tương quan với giới tính (`Cramér's V = 0,30`) cần được kiểm định và theo dõi sát khi thu thập hồ sơ mới.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---:|---:|---:|---|
| Nam | 855 | 0.56 | 0.74 | `FPR = 0.34`, `PPV = 0.72`; `DI` giới tính đạt `0.95`, `EO = 0.09` |
| Nữ | 122 | 0.53 | 0.66 | `FPR = 0.42`, `PPV = 0.58`; cần theo dõi chênh `TPR` (`0.09`) và `PPV` (`0.13`) |
| dưới 50 | 937 | 0.55 | 0.73 | `FPR = 0.35`, `PPV = 0.70`; `DI` nhóm tuổi đạt `0.99` |
| 50 trở lên | 40 | 0.55 | 0.88 | Nhóm nhỏ (`n < 50`), kết luận dè dặt; `FPR = 0.30`, `PPV = 0.68`, chênh `TPR` (`EO = 0.15 > 0.10`) |
| NOI_THANH | 427 | 0.55 | 0.73 | `FPR = 0.32`, `PPV = 0.75`; `DI` khu vực đạt `0.99`, `EO = 0.09` |
| NGOAI_THANH | 358 | 0.56 | 0.72 | `FPR = 0.34`, `PPV = 0.73` |
| TINH_LAN_CAN | 192 | 0.56 | 0.81 | `FPR = 0.41`, `PPV = 0.54`; `DI` khu vực tăng từ `0.47` (v1) lên `0.99`, đánh đổi chênh `PPV = 0.21` |

## 8. Cân nhắc đạo đức

- **Bỏ cột nhạy cảm chưa đủ đảm bảo công bằng:** Dữ liệu vẫn có thể chứa biến đại diện gián tiếp (ví dụ mẫu bỏ trống ở `nam_kinh_nghiem` có liên hệ với giới tính), nên bắt buộc đo kết quả công bằng đầu ra sau mỗi lần huấn luyện và rà giao thoa `gioi_tinh × khu_vuc`.
- **Thiên lệch nhãn lịch sử:** Vì nhãn huấn luyện là quyết định cũ của nhân viên chứ không phải hiệu suất lái xe an toàn thực tế, tối ưu độ chính xác mù quáng sẽ chỉ học lại thiên lệch cũ. Cần thay thế dần bằng nhãn an toàn lái xe thực tế sau `6–12` tháng vận hành.
- **Quyền được giải thích và khiếu nại:** Mọi ứng viên không được duyệt phải nhận thông báo bằng lời thường nêu lý do liên quan công việc có thể cải thiện được (không dùng yếu tố ngoài tầm kiểm soát như nơi ở, tuổi, giới tính) và có quyền yêu cầu nhân viên xem xét lại.
- **Bảo vệ dữ liệu cá nhân:** Thuộc tính nhân khẩu học giữ lại để kiểm định phải nằm tách biệt ở lớp `HAN_CHE`, chỉ Nhóm Kiểm định mô hình và DPO được truy cập theo mục đích kiểm định, không suy đoán giới tính từ tên khi bị khuyết và tuân thủ Luật 91/2025/QH15 cùng Điều 4a Quy định (EU) 2026/1744.

## 9. Khuyến cáo và giới hạn

- **Không duyệt triển khai tự động hoàn toàn:** DriverFast v2 chỉ được vận hành ở chế độ hỗ trợ (`HO_TRO`) với nhân viên tuyển dụng ký quyết định cuối cùng và không được tự động đóng hồ sơ khi chưa có con người rà soát.
- **Giới hạn cỡ mẫu nhỏ:** Nhóm ứng viên từ `50` tuổi trở lên chỉ có `40` hồ sơ (`n < 50`) và các ô giao thoa nhỏ (như `Nữ × TINH_LAN_CAN`) có độ bất định thống kê cao; không được kết luận "đã đạt công bằng tuyệt đối" khi khoảng tin cậy 95% còn rộng hoặc chứa ngưỡng `0,80`.
- **Bắt buộc kiểm định lại định kỳ:** Phải thu thập đầy đủ dữ liệu kinh nghiệm lái xe (giảm tỷ lệ bỏ trống), thiết lập nhãn kết quả an toàn lái xe thực tế, kiểm định công bằng độc lập lại tối thiểu hằng năm (trước `2027-09`) hoặc ngay khi đổi đặc trưng, ngưỡng, tập dữ liệu hay mở rộng sang thị trường mới.
- **Công bố đầy đủ đánh đổi:** Khi giảm thiểu thiên lệch, độ chính xác so với nhãn cũ hoặc một chỉ số công bằng phụ khác có thể biến động; Ủy ban Quản trị AI phải được xem đầy đủ mọi đánh đổi trước khi quyết định phê duyệt có điều kiện hay trả lại.

## 10. Tóm tắt cho ứng viên

DriverFast là công cụ máy tính hỗ trợ bộ phận tuyển dụng của CaseCo xem xét nhanh hồ sơ đăng ký tài xế dựa trên các tiêu chí gắn trực tiếp với công việc như kết quả bài kiểm tra lái xe và luật giao thông, lịch sử vi phạm giao thông, kinh nghiệm lái xe và loại phương tiện đăng ký. Công cụ này không sử dụng giới tính, độ tuổi, tình trạng hôn nhân, khu vực sinh sống hay loại điện thoại của bạn để chấm điểm hồ sơ.

Mọi kết quả từ hệ thống chỉ mang tính gợi ý hỗ trợ; nhân viên tuyển dụng của CaseCo luôn là người trực tiếp xem xét và đưa ra quyết định cuối cùng đối với hồ sơ của bạn. Nếu hồ sơ chưa được duyệt ở lần nộp hiện tại, bạn sẽ nhận được thông báo rõ ràng bằng ngôn ngữ dễ hiểu nêu hai yếu tố chính cần cải thiện cùng gợi ý cụ thể để bạn có thể ôn tập, bổ sung thông tin và nộp lại.

Nếu bạn thấy kết quả chưa chính xác hoặc muốn trình bày thêm thông tin, bạn có toàn quyền yêu cầu xem xét lại và gửi khiếu nại qua nút phản hồi trên ứng dụng, hộp thư hỗ trợ tuyển dụng hoặc tổng đài của CaseCo. Nhân viên tuyển dụng phụ trách sẽ tiếp nhận và kiểm tra lại hồ sơ của bạn bằng con người trong vòng ba ngày làm việc.
