# Nộp bài · Ngày 13

1. Fork repo này, đặt tên `K5-L3-Track5-DAY13-TenNhom-IncidentAssurance`, clone fork về máy và chạy `python3 check_setup.py`.
2. Chép `capstone/` của nhóm từ fork Ngày 12. Giữ mục “Bảo đảm và sự cố” của `charter-v0.md` và thư mục `capstone/bao-ve/` của repo này.
3. Làm trên nhánh `main` của fork. Không mở pull request vào repo đề bài.
4. Trước mỗi mốc, chạy lệnh tương ứng rồi đẩy lên:

```bash
python3 -m labkit --truoc-buoi   # trước 12:00 ngày học
python3 -m labkit                # cuối Lab 13
python3 -m labkit --capstone     # trước 23:59
python3 -m labkit --cong-nghe    # trước 23:59, phần công nghệ bảo đảm
```

5. Mỗi thành viên nộp **link fork** trên LMS, và nộp **phiếu đánh giá đồng đẳng** riêng trên LMS. Phiếu đồng đẳng không đưa vào fork.

| Mốc | File phải có | Chấm |
|---|---|---|
| Trước 12:00 ngày học | `ngay-13/kpi.csv`; `capstone/van-hanh/kpi.csv`, `lo-trinh.csv`, `lo-trinh.md`, `so-tay-su-co.md` (bản v0); `capstone/bao-ve/bao-ve.md` mục 1–3; slide hoặc link slide trong `capstone/bao-ve/` | Chu trình 3 trong [Lab 13](RUBRIC.md#lab-13-nhóm-100-điểm). Hội đồng chấm slide đã khóa |
| Cuối Lab 13 (1:25) | `ngay-13/phan-loai-su-co.csv`, `dieu-khoan-thieu.csv`, `dien-tap.md`, `che-do-an-toan.txt`, `hanh-dong.csv`, `lab-13.md`; `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.*` | [Lab 13, 100 điểm](RUBRIC.md#lab-13-nhóm-100-điểm) |
| Trước 23:59 cùng ngày (giờ Việt Nam) | `so-tay-su-co.md` đã sửa sau diễn tập; mục Ngày 13 trong `charter-v0.md`; `capstone/bao-ve/bao-ve.md` mục 4–5 (hỏi đáp và việc đã sửa) | [Capstone](RUBRIC.md#capstone-nhóm-chưa-đạt--đạt--tốt) |
| Trước 23:59 cùng ngày (giờ Việt Nam) | `cong-nghe/` (năm bài A–E đã làm, `nhan-pii.jsonl`, `thu-ma-kh.json`, `cau-tan-cong.json`, `novalm-mlbom.json` do nhóm viết, `nhan-chung/` nếu có); `ngay-13/cong-nghe.csv` | [Công nghệ bảo đảm](RUBRIC.md#công-nghệ-bảo-đảm-nhóm-20-điểm) |

**Đẩy cả thư mục `ket-qua/`.** Giảng viên đếm lại từ nhật ký và thử lại cấu hình khoanh vùng của nhóm.

Slide nộp lúc 12:00 là bản hội đồng chấm. Trong giờ nghỉ 1:25–1:30 nhóm chỉ được thay slide “1 phút sự cố”.
