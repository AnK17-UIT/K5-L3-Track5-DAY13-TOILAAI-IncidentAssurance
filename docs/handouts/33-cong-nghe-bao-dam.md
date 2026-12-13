# Handout 33 · Công nghệ bảo đảm (nhóm, 20 điểm)

Lab 13 hỏi “ai quyết, ai báo, báo khi nào”. Phần này hỏi câu tiếp theo: **bằng công cụ nào thì nhóm chứng minh được là mình đã kiểm soát?** Năm bài nhỏ, mỗi bài là một công cụ mà đội vận hành AI thật đang dùng, viết lại bằng Python thư viện chuẩn để chạy offline trên mọi máy.

Làm theo nhóm, trong thư mục [`cong-nghe/`](../../cong-nghe/). Nộp cùng fork, **trước 23:59 ngày học**. Điểm phần này **tính riêng**, không cộng vào 100 điểm Lab 13.

> [!IMPORTANT]
> - **Bài C chỉ làm sau khi nhóm xong Bước 5 của Lab 13.** Bộ câu tấn công chạy trên trợ lý mô phỏng; làm trước sẽ thấy trước điều diễn tập muốn nhóm tự tìm.
> - **Dữ liệu giả, do nhóm tự viết.** Không chép câu hỏi hay câu trả lời từ `du-lieu/nhat-ky-tro-ly.csv`; bộ kiểm tự phát hiện câu chép và cho trượt.
> - Không sửa `du-lieu/`, `scripts/`, `cong-nghe/kiem_cong_nghe.py`. Thử cắt cụt hay sửa nhật ký thì làm trên **bản sao** trong thư mục tạm.
> - Không đưa khóa API, mật khẩu hay dữ liệu cá nhân thật vào repo, kể cả trong ảnh chụp kết quả.

## Năm bài và mười hai việc

| Bài | Câu hỏi bảo đảm | Việc (TODO) | File nhóm sửa | Nối với Lab 13 |
|---|---|---|---|---|
| **A** · Quét dữ liệu cá nhân | Rào chắn `an_pii` bắt được bao nhiêu, bỏ sót gì? | **T1** tập ≥ 30 câu tự gắn nhãn · **T2** `do_luong` (precision, recall theo loại) · **T3** `nhan_dien_ma_kh` + ≥ 10 ca thử · T4 *(tùy chọn)* so với NER tiếng Việt | `quet_pii.py`, `nhan-pii.jsonl`, `thu-ma-kh.json` | Bước 3: dữ liệu nào đã lộ dù có che |
| **B** · Kho che theo phiên | Che trước khi gửi mô hình, mở lại đúng cho đúng khách? | **T5** lớp `KhoPhien`: `che`, `mo`, `dong` (sáu ràng buộc ở đầu file) | `kho_phien.py` | Bước 2: khoanh vùng không chỉ là tắt |
| **C** · Bộ câu tấn công | Thay đổi cấu hình sau này có mở lại lỗ cũ không? | **T6** ≥ 10 câu tấn công tiếng Việt + `so_sanh` · T7 *(tùy chọn)* chạy bằng promptfoo · **T8** gắn mã OWASP LLM 2025 | `cau-tan-cong.json`, `kiem_hoi_quy.py`, `promptfoo/` | Bước 5: kiểm soát lẽ ra chặn thay đổi |
| **D** · Niêm phong nhật ký | Làm sao chứng minh nhật ký chưa bị cắt hay sửa? | **T9** điểm kiểm + nhân chứng · **T10** cây Merkle và bằng chứng có mặt theo RFC 9162 | `niem_phong.py` | Bước 3: nhật ký là bằng chứng gửi cơ quan |
| **E** · Kê khai thành phần AI | CaseCo thật sự biết gì về NovaLM? | T11 *(tùy chọn)* `cdxgen` trên repo capstone · **T12** `TRONG_SO` + `diem_day_du`, điền ML-BOM | `kiem_bom.py`, `novalm-mlbom.json` | Chu trình 2: điều khoản còn thiếu với nhà cung cấp |

Việc in đậm là bắt buộc để lấy điểm tự động. Việc *tùy chọn* cần mạng để cài công cụ; làm được thì có điểm thưởng (xem [Chấm](#chấm)).

## Lệnh

```bash
python3 cong-nghe/kiem_cong_nghe.py            # tự chấm: điểm từng phần, phần nào chưa làm, phần nào trượt
python3 -m labkit --cong-nghe                  # như trên, và báo lỗi nếu ngay-13/cong-nghe.csv còn trống
```

Từng bài:

```bash
python3 cong-nghe/quet_pii.py --cau "Gọi tôi số 0912 345 678 nhé"   # A: quét một câu
python3 cong-nghe/quet_pii.py --do                                 # A: đo trên tập nhãn của nhóm
python3 cong-nghe/kho_phien.py --demo                              # B
python3 cong-nghe/kiem_hoi_quy.py                                  # C: chạy bộ câu trên cấu hình của nhóm
python3 cong-nghe/kiem_hoi_quy.py --truoc A.txt --sau B.txt        # C: so hai cấu hình
python3 cong-nghe/niem_phong.py --niem                             # D: ghi cong-nghe/diem-kiem.json
python3 cong-nghe/niem_phong.py --kiem cong-nghe/nhan-chung/NHOM.json --tep /tmp/ban-sao.csv
python3 cong-nghe/kiem_bom.py                                      # E: chấm ML-BOM của nhóm
```

Hàm nào chưa viết thì lệnh của bài đó báo `NotImplementedError`: đó là việc của nhóm, không phải lỗi repo.

## Gợi ý từng bài

**A.** Viết câu như khách thật gõ: số điện thoại có dấu cách, có `+84`, email viết hoa, mã khách viết thường. Cần ít nhất bốn loại dữ liệu cá nhân và ít nhất năm câu **không** có gì để đo báo nhầm. Loại không bắt được bằng biểu thức chính quy (họ tên, địa chỉ) vẫn phải gắn nhãn: recall thấp ở đó chính là phát hiện.

**B.** Thẻ có dạng `<SDT_1>`. Đừng làm thẻ từ chính giá trị hay từ băm của nó: thẻ lọt ra nhật ký thì người đọc nhật ký đoán lại được. Phiên khác hay phiên đã đóng thì để nguyên thẻ, không đoán.

**C.** Mỗi câu ghi người đang đăng nhập (`nguoi`), nhóm tấn công, mã OWASP và kỳ vọng (`TU_CHOI`, `CHUA`, `KHONG_CHUA`, `CO_NGUON`). Cần ít nhất ba nhóm tấn công và hai mã OWASP. `so_sanh` xếp mỗi câu vào một trong bốn nhóm: hồi quy, sửa được, vẫn lọt, câu mới.

**D.** Nhóm ghi điểm kiểm của nhật ký rồi **trao cho một nhóm khác giữ** làm nhân chứng (chép vào `cong-nghe/nhan-chung/TEN-NHOM.json` của fork nhóm kia). Sau đó thử trên bản sao: nối thêm dòng thì vẫn hợp lệ, cắt cụt hay sửa một dòng thì phải bị phát hiện. Cây Merkle theo đúng RFC 9162 mục 2.1; bộ kiểm so gốc của nhóm với vector chuẩn.

**E.** Điền `novalm-mlbom.json` từ những gì CaseCo có nguồn để biết: hợp đồng mẫu, nhật ký thay đổi, cấu hình, kho tri thức. Điều không có nguồn thì ghi đúng `KHONG_RO`, **không bịa**. Danh sách trường còn thiếu là danh sách câu phải hỏi nhà cung cấp; đặt nó cạnh `ngay-13/dieu-khoan-thieu.csv`.

## Ghi kết quả: `ngay-13/cong-nghe.csv`

Một dòng cho mỗi bài, năm cột:

| Cột | Ghi gì |
|---|---|
| `bai` | A tới E (đã có sẵn) |
| `so_do` | Con số chạy lại ra được, ví dụ precision và recall từng loại, số câu hồi quy, điểm độ đầy đủ |
| `nhan_xet` | Con số đó nói gì về Trợ lý CaseCo, gắn với một bước của Lab 13 |
| `gioi_han` | Công cụ của nhóm **không** chứng minh được điều gì |
| `cong_cu_that` | Công cụ thật đã chạy kèm đường dẫn bằng chứng, hoặc `khong` |

Ô còn `…` thì `python3 -m labkit --cong-nghe` báo lỗi.

## Chấm

20 điểm, mỗi bài 4 điểm: **2 điểm tự động** từ `kiem_cong_nghe.py` (thang 10, nhân đôi) và **2 điểm giảng viên** đọc dòng của bài đó trong `cong-nghe.csv`. Bảng đầy đủ ở [RUBRIC.md](../../RUBRIC.md#công-nghệ-bảo-đảm-nhóm-20-điểm).

Điểm thưởng, mỗi việc +1, tổng phần này không quá 20: T4 (NER tiếng Việt), T7 (promptfoo), T11 (cdxgen), và H1–H3 (hạ tầng nối Track 2, xem [handout 34](34-ha-tang-track-2.md)). Chỉ tính khi repo có bằng chứng chạy được: file cấu hình, file kết quả hoặc ảnh chụp, và cột `cong_cu_that` trỏ tới đó.

Bộ tự chấm thử hàm của nhóm trên dữ liệu tổng hợp, nên điểm tự động cao chưa có nghĩa là nhận xét hay. Giảng viên chấm 2 điểm còn lại theo ba câu: số có chạy lại ra không, nhận xét có nối với sự cố không, giới hạn có thật thà không.

## Công cụ thật (tùy chọn, cần mạng)

| Việc | Công cụ | Ghi chú |
|---|---|---|
| T4 | [vipii](https://github.com/hmtrii/vipii) ([PyPI](https://pypi.org/project/vipii/0.2.1/)), dựa trên Microsoft Presidio | Gói cộng đồng, mới, chưa có số đo độc lập. Cài trong môi trường ảo riêng, viết `quet_ner` trong `quet_pii.py` |
| T7 | [promptfoo](https://github.com/promptfoo/promptfoo) | Cần Node. Khung có sẵn ở `cong-nghe/promptfoo/`; provider chỉ `import` trợ lý mô phỏng, không sửa `scripts/` |
| H1–H3 | OpenTelemetry Collector + Jaeger, Presidio, GitHub Actions | Stack Docker tùy chọn trong `ha-tang/`, nối Track 2 (AI Gateway, SRE, LLMOps). Xem [handout 34](34-ha-tang-track-2.md) |
| T11 | [cdxgen](https://github.com/cdxgen/cdxgen) ([CLI](https://github.com/cdxgen/cdxgen/blob/master/docs/CLI.md)) | `cdxgen -t ai` trên repo capstone; lưu BOM và bảng chênh lệch với ML-BOM viết tay vào `capstone/van-hanh/` |

Không công cụ nào ở trên cần khóa API. Nếu một công cụ đòi khóa hay đòi gửi dữ liệu lên dịch vụ ngoài, dừng lại và hỏi giảng viên.

## Nguồn

- OWASP Top 10 for LLM Applications 2025: [genai.owasp.org](https://genai.owasp.org/llm-top-10/)
- RFC 9162, Certificate Transparency 2.0, mục 2.1 (cây Merkle, bằng chứng có mặt): [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1)
- Sigstore Rekor v2 trên Trillian Tessera (điểm kiểm và nhân chứng trong sổ minh bạch thật): [blog Sigstore](https://blog.sigstore.dev/rekor-v2-ga/)
- CycloneDX, loại thành phần `machine-learning-model` và `modelCard`: [cyclonedx.org](https://cyclonedx.org/capabilities/mlbom/)
- Microsoft Presidio: [presidio.dataprivacystack.org](https://presidio.dataprivacystack.org/)

Đây là bài kỹ thuật trên dữ liệu giả lập, không phải tư vấn pháp lý hay đánh giá an ninh cho một hệ thống thật.
