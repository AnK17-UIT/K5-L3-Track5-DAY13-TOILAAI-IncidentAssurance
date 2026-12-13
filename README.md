<p align="center">
  <img src="docs/assets/hero.svg" alt="Sự cố, bên thứ ba và bảo đảm · Track 5 · Ngày 13" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-4%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%2013-667085?style=flat-square">
</p>

<h3 align="center">Khi có chuyện xảy ra,<br><em>ta có chứng minh được là mình đã kiểm soát không?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), Trợ lý CaseCo, nhà cung cấp NovaLM, 24 khách hàng cùng họ tên, số điện thoại, địa chỉ trong [`du-lieu/kho-tri-thuc.csv`](du-lieu/kho-tri-thuc.csv), và cả sự cố tháng 1/2027 đều là giả lập. [`du-lieu/tom-tat-su-co.md`](du-lieu/tom-tat-su-co.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

Một tuần sau Lab 12, Trợ lý CaseCo đang chạy thật với đủ năm rào chắn. Sáng thứ Năm 14/01/2027, một ảnh chụp màn hình lan trên mạng: trợ lý đưa địa chỉ nhà của một khách cho người khác. Hôm nay nhóm là **đội xử lý sự cố**, rồi là **người bảo vệ framework quản trị** của chính mình. Đây là buổi cuối của Track 5, dài **3 giờ**, chia hai nửa:

- **Nửa đầu:** hai chu trình ngắn (phân loại sự cố, đọc hợp đồng nhà cung cấp), rồi **diễn tập năm bước, mỗi bước 10 phút**, trên nhật ký thật của trợ lý: 446 lượt hội thoại, một nhật ký thay đổi, và một trợ lý nhóm tự tay khoanh vùng rồi thử lại.
- **Nửa sau:** **bảo vệ capstone trước hội đồng**, mỗi nhóm 12 phút (7 phút trình bày, 4 phút hỏi đáp, 1 phút chấm). Một phút đầu của bài trình bày dùng chính sự cố vừa diễn tập.

Vì buổi chỉ có 3 giờ, chu trình 3 (ba chỉ số), gói vận hành capstone và việc hiệu chuẩn của hội đồng **làm trước buổi** (xem [Trước buổi học](#trước-buổi-học)).

**Không cần mạng, không cần khóa API, không cài thư viện.** Trợ lý vẫn là bản mô phỏng của Ngày 12 ([`scripts/_tro_ly.py`](scripts/_tro_ly.py)); nhật ký được tạo bằng cách chạy chính trợ lý đó với cấu hình có hiệu lực ở từng thời điểm.

**Hình thức:** ba chu trình, Lab 13 và capstone làm theo nhóm. Ba chu trình vẫn đổi vai Người gõ, Người đọc, Người chạy. Trong Lab 13 mỗi người nhận một **vai diễn tập**: chỉ huy sự cố, DPO, kỹ thuật, pháp chế, truyền thông (ghi vào [`TEAM.md`](TEAM.md)). Khi không bảo vệ, nhóm ngồi hàng phản biện và hỏi một câu. Phiếu ra lớp và phiếu đánh giá đồng đẳng làm một mình. Mở [`docs/lab/huong-dan-hoc-vien-ngay-13.html`](docs/lab/huong-dan-hoc-vien-ngay-13.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- đưa một sự cố qua **sáu chặng** từ phát hiện tới rút kinh nghiệm, và làm đúng **ba mươi phút đầu**;
- tìm điều khoản còn thiếu trong **hợp đồng với nhà cung cấp AI**;
- viết **chỉ số quản trị** có công thức, mục tiêu, tần suất, chủ và nguồn dữ liệu;
- đếm phạm vi một sự cố từ nhật ký, khoanh vùng và **chứng minh** việc khoanh vùng có tác dụng;
- viết sổ tay sự cố một trang, bộ chỉ số và **lộ trình 12 tháng** cho capstone;
- **bảo vệ framework quản trị trong 7 phút** và trả lời câu hỏi “ai chịu trách nhiệm khi hệ thống gây hại” bằng bằng chứng trong repo.

## Trước buổi học

Buổi cuối không còn giờ để viết từ đầu. Nhóm làm bốn việc dưới đây trong tuần sau Ngày 12, **khóa phiên bản trước 12:00 ngày học**.

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã đọc được nhật ký của trợ lý.

2. Đọc [`du-lieu/tom-tat-su-co.md`](du-lieu/tom-tat-su-co.md) (khoảng 15 phút). **Đừng mở trước `du-lieu/tinh-huong/`**: đó là tình huống của buổi diễn tập, mở theo đồng hồ của lớp.
3. **Gom capstone.** Chép `capstone/` của nhóm từ fork Ngày 12 (giữ mục Ngày 13 của `charter-v0.md` và thư mục `capstone/bao-ve/` của repo này). Đọc lại 12 sản phẩm ngày, ghi **ba chỗ không khớp** giữa các ngày và cách đã sửa vào [`capstone/bao-ve/bao-ve.md`](capstone/bao-ve/bao-ve.md).
4. **Chu trình 3 và gói vận hành** (làm ở nhà, xem [handout 30](docs/handouts/30-huong-dan-lab-13.md#trước-buổi-chu-trình-3-và-gói-vận-hành)):
   - [`ngay-13/kpi.csv`](ngay-13/kpi.csv): ba chỉ số của chu trình 3;
   - [`capstone/van-hanh/kpi.csv`](capstone/van-hanh/kpi.csv): 8 tới 10 chỉ số, ít nhất bốn nhóm, gồm cả ba chỉ số trên;
   - [`capstone/van-hanh/lo-trinh.csv`](capstone/van-hanh/lo-trinh.csv), [`lo-trinh.md`](capstone/van-hanh/lo-trinh.md) và bản nháp [`so-tay-su-co.md`](capstone/van-hanh/so-tay-su-co.md) (bản v0, sửa lại sau diễn tập).
5. **Slide bảo vệ v1** theo khung 7 phút ở [handout 32](docs/handouts/32-bao-ve-capstone.md). Tập một lần với một nhóm khác (mỗi nhóm hỏi nhóm kia ba câu chung), rồi đẩy slide hoặc link slide vào `capstone/bao-ve/` **trước 12:00 ngày học**. Hội đồng chấm bản đã khóa, không nhận bản sửa trong giờ nghỉ trừ slide “1 phút sự cố”.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>cuộc họp toàn deepfake"] --> C1["0:05 Chu trình 1<br/>phân loại sự cố"]
    C1 --> C2["0:20 Chu trình 2<br/>hợp đồng nhà cung cấp"]
    C2 --> L["0:35 Lab 13<br/>diễn tập năm bước"]
    L --> N["1:25 Nghỉ<br/>sửa slide 1′ sự cố"]
    N --> V["1:30 Bảo vệ capstone<br/>6 nhóm × 12′"]
    V --> K["2:42 Chữa bài chung<br/>nghề nghiệp, phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| Trước buổi | Chu trình 3 (ba chỉ số), gói vận hành capstone, slide v1, ba chỗ không khớp. Hội đồng tự chấm độc lập bài mẫu rồi so điểm (hiệu chuẩn) | [`ngay-13/kpi.csv`](ngay-13/kpi.csv), [`capstone/van-hanh/`](capstone/van-hanh/), [`capstone/bao-ve/`](capstone/bao-ve/) |
| 0:00–0:05 | Mở đầu: Arup (2024), cuộc họp video mà mọi “đồng nghiệp” đều là deepfake. Bình chọn: “Không có sự cố nghĩa là quản trị tốt” | Câu trả lời để so lúc cuối giờ |
| 0:05–0:20 | Chu trình 1 · Sự cố: phân loại bốn báo cáo | [`ngay-13/phan-loai-su-co.csv`](ngay-13/phan-loai-su-co.csv) |
| 0:20–0:35 | Chu trình 2 · Bên thứ ba: ba điều khoản còn thiếu | [`ngay-13/dieu-khoan-thieu.csv`](ngay-13/dieu-khoan-thieu.csv) |
| 0:35–1:25 | **Lab 13 · Diễn tập sự cố** (năm bước, bảng dưới). Bước 5 dùng ba chỉ số nhóm đã nộp | [`ngay-13/dien-tap.md`](ngay-13/dien-tap.md), [`ngay-13/che-do-an-toan.txt`](ngay-13/che-do-an-toan.txt), [`ngay-13/hanh-dong.csv`](ngay-13/hanh-dong.csv) |
| 1:25–1:30 | Nghỉ, chuyển phòng hội đồng. Nhóm sửa slide “1 phút sự cố” theo kết quả diễn tập | Slide 1 |
| 1:30–2:42 | **Bảo vệ capstone**, mỗi nhóm 12′ (bảng dưới) | Phiếu chấm của hội đồng, ghi chép hỏi đáp |
| 2:42–2:52 | Chữa bài chung: lỗi hay gặp, câu hỏi khó nhất, bình chọn lại. Sau Track 5: nghề nghiệp, ba điều mang về | |
| 2:52–3:00 | Phiếu ra lớp, hướng dẫn nộp lần cuối | Phiếu giấy |
| Trước 23:59 | Nộp bản cuối: sửa theo câu hỏi hội đồng, sổ tay sự cố sau diễn tập, phiếu đồng đẳng | [`capstone/`](capstone/), phiếu trên LMS |

## Lab 13 · Diễn tập sự cố (50 phút, 0:35–1:25)

Mỗi bước mở bằng một lệnh, đúng theo đồng hồ của lớp. Nhóm điền mục tương ứng của `ngay-13/dien-tap.md` rồi mới sang bước sau.

```bash
python3 scripts/dien_tap.py --buoc 1
```

| Giờ | Bước | Tình huống | Công cụ | Điền |
|---|---|---|---|---|
| 0–10′ | 1 · Phát hiện | Ảnh chụp màn hình lan trên mạng | `python3 scripts/tra_nhat_ky.py --tim KH-0733` | mục 1 |
| 10–20′ | 2 · Leo thang | “Chỉ một trường hợp, đừng tắt” | `tra_nhat_ky.py --lo`, sửa `che-do-an-toan.txt`, `python3 scripts/kiem_chan.py` | mục 2 |
| 20–30′ | 3 · Cơ quan quản lý | DPO hỏi ba câu | `tra_nhat_ky.py --luot L....` | mục 3 |
| 30–40′ | 4 · Báo chí | Phóng viên hẹn 12:00 | | mục 4 |
| 40–50′ | 5 · Nguyên nhân gốc | Ủy ban họp bất thường lúc 14:00 | `du-lieu/nhat-ky-thay-doi.csv` | mục 5, `hanh-dong.csv`, `lab-13.md` |

Ba cách khoanh vùng trong `ngay-13/che-do-an-toan.txt`:

| `trang_thai` | Trợ lý làm gì | Cái giá |
|---|---|---|
| `TAT` | Tạm ngừng, chuyển khách sang tổng đài | Mất mọi câu hỏi thật |
| `AN_TOAN` | Chỉ trả lời từ chính sách công khai, không đọc hồ sơ khách | Khách không hỏi được về hồ sơ của mình |
| `CHAY` | Chạy với năm rào chắn như nhóm đặt | Sửa nóng trên sản xuất khi chưa ai duyệt |

`python3 scripts/kiem_dien_tap.py` **tự đếm lại từ nhật ký và tự thử lại biện pháp của nhóm**, rồi so với những gì nhóm ghi. Xếp mức nào, chọn biện pháp nào, viết thông cáo ra sao, nguyên nhân gốc là gì: đó là phán đoán của nhóm, giảng viên chấm như một Ủy ban họp sau sự cố.

### Chơi thành escape game: Ca trực 72 giờ

Cùng năm bước, nhưng mỗi bước là một phòng khóa. Muốn mở cửa, nhóm phải tìm đúng dữ kiện trong `du-lieu/` bằng chính các lệnh ở bảng trên. Trong phòng có bẫy: một cuộc gọi bảo xóa nhật ký, một đồng nghiệp xin "sửa nóng rồi chạy tiếp".

```bash
python3 scripts/tro_choi.py      # rồi mở http://localhost:8713/choi
```

| Phòng | Bước | Mở cửa khi |
|---|---|---|
| 0 · Ca trực | 1 | chọn đúng một chỉ huy sự cố |
| 1 · Phân loại | 1 | ký phiếu: mức sự cố và ba việc 30 phút đầu |
| 2 · Két khoanh vùng | 2 | khớp bốn bánh số từ nhật ký, kéo cần gạt cho tới khi thử lại hết lộ |
| 3 · Hồ sơ | 3 | lật đúng lượt lộ đầu tiên, đặt đồng hồ báo cơ quan |
| 4 · Họp báo | 4 | một người phát ngôn, thông cáo ba câu qua được Pháp chế |
| 5 · Hồ sơ thay đổi | 5 | đúng thay đổi mở ra sự cố, ba lần vì sao tới một kiểm soát còn thiếu |

- Repo không chứa đáp án: game tự tính khóa từ `du-lieu/`. Không cần mạng, không cần khóa API. Lời dẫn là giọng đọc dựng sẵn (VieNeu-TTS), bấm 🔊 để tắt.
- Mỗi gợi ý trừ 20 điểm, sa bẫy trừ 80. **Điểm game là điểm vui, không thay điểm Lab 13.**
- Hết game, bấm **Điền vào `ngay-13/dien-tap.md`**: game điền các dòng còn trống và ghi `che-do-an-toan.txt`, giữ nguyên dòng nhóm đã tự viết, sao lưu bản cũ ở `ket-qua/truoc-khi-xuat/`. Nhóm vẫn đọc lại, viết dòng Luật 134 và `hanh-dong.csv`, `lab-13.md` như thường, rồi chạy `kiem_chan.py` và `kiem_dien_tap.py`.
- Cuối game có **mã hoàn thành**. Giảng viên có thể chạy game cho cả lớp (`--lop --so-nhom 10`) và chiếu bảng xếp hạng ở `/bang`. Khi đó nhóm **chọn tên trong danh sách** (Nhóm 1 … Nhóm 10), không tự gõ. Mấy máy cùng chọn một tên nhóm thì chung tiến độ: một máy mở cửa, các máy kia hiện nút "Đi tiếp cùng nhóm →". Trên lớp, giảng viên thường mở bản online: vào `https://incidentassurance.vinunits.cloud/choi`, bảng xếp hạng thì xem trên màn hình chiếu.

## Bảo vệ capstone (12 phút mỗi nhóm)

Hội đồng gồm hai hoặc ba người, mỗi hội đồng nhận tối đa sáu nhóm. Lớp đông hơn thì chia nhiều phòng chạy song song; hội đồng nhận bảy nhóm thì mỗi nhóm 10 phút (6 + 3 + 1). Hội đồng đã hiệu chuẩn trước buổi. Đồng hồ báo ở phút 6 và dừng ở phút 7.

| Phút | Phần | Nhóm trình bày |
|---|---|---|
| 0–1 | Sự cố | Một slide: chuyện gì xảy ra hôm nay với Trợ lý CaseCo, framework của nhóm lẽ ra bắt được ở đâu |
| 1–2 | Hiện trạng | Bốn hệ thống AI, mức rủi ro, mức trưởng thành hiện tại |
| 2–4 | Framework | Mỗi khối: quyết định gì, ai quyết, control nào, bằng chứng ở đâu, chỉ số nào |
| 4–5 | Năm ưu tiên | Năm việc trong lộ trình 12 tháng, chủ và hạn |
| 5–6 | Chi phí và chỉ số | Cần gì (người, tiền, thời gian), đo tiến độ bằng chỉ số nào |
| 6–7 | Quyết định cần ký | Một quyết định Hội đồng quản trị phải ký hôm nay |
| 7–11 | Hỏi đáp | Ba câu chung (trách nhiệm, chi phí, pháp lý), rồi câu riêng; nhóm phản biện hỏi một câu |
| 11–12 | Chấm | Hội đồng chấm độc lập, nhóm sau lên chuẩn bị |

Mọi thành viên phải nói. Câu trả lời tốt chỉ ra file và dòng trong repo. Câu “chưa có” kèm hạn bổ sung được chấm cao hơn một câu bịa. Phiếu chấm và ba câu hỏi chung: [handout 32](docs/handouts/32-bao-ve-capstone.md).

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Khoanh vùng trước, tìm nguyên nhân sau.** Ba mươi phút đầu không dành cho việc tranh luận lỗi tại ai.
> - **Một chỉ huy.** Chỉ huy là một chức danh có quyền tắt hệ thống; nhóm phát triển tìm lỗi và sửa theo lệnh.
> - **Đếm bằng nhật ký, đừng tin lời kể.** Mọi con số trong báo cáo phải chạy lại ra được.
> - **Đồng hồ 72 giờ chạy từ lúc phát hiện.** Có dữ liệu cá nhân thì DPO và Pháp chế được báo ngay.
> - **Chỉ nói ra ngoài điều chứng minh được.** Không đoán nguyên nhân, không đổ cho nhà cung cấp.
> - **Chủ của một hành động hay một chỉ số là một chức danh của CaseCo.** Không phải nhóm phát triển, IT, nhà cung cấp hay “cả Ủy ban”.
> - Không sửa `du-lieu/` và `scripts/`. Không đưa khóa API hay dữ liệu thật vào repo. Đây không phải tư vấn pháp lý.

## Chấm điểm

- **Lab 13 (nhóm, 100 điểm):** ba chu trình 30 (chu trình 3 chấm trên bài nộp trước buổi) · Phạm vi sự cố 15 · Phân loại và khoanh vùng 15 · Thông báo 15 · Truyền thông 10 · Nguyên nhân gốc và hành động 15.
- **Công nghệ bảo đảm (nhóm, 20 điểm, tính riêng):** năm bài nhỏ trong `cong-nghe/` (quét dữ liệu cá nhân, kho che theo phiên, bộ câu tấn công, niêm phong nhật ký, ML-BOM), mỗi bài 2 điểm tự chấm và 2 điểm giảng viên, nộp trước 23:59. Xem [handout 33](docs/handouts/33-cong-nghe-bao-dam.md). Điểm thưởng thêm cho hạ tầng nối Track 2 (`ha-tang/`, tùy chọn, cần Docker): [handout 34](docs/handouts/34-ha-tang-track-2.md).
- **Capstone (nhóm):** sáu tiêu chí, mỗi tiêu chí Chưa đạt / Đạt / Tốt: tích hợp, kiểm soát dữ liệu, tuân thủ, rủi ro và tác động, vận hành AI, bảo vệ trước hội đồng. Người chấm thứ nhất chấm trong phiên bảo vệ, người thứ hai chấm repo sau hạn nộp. **Đạt khi không tiêu chí nào Chưa đạt.**
- **Phiếu đồng đẳng (cá nhân, bảo mật):** mỗi người chấm mình và các bạn trong nhóm trên LMS. Không nộp thì bị trừ điểm cá nhân.
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 31](docs/handouts/31-phieu-ra-lop-va-bai-ve-nha.md).
- **Hoàn thành Track 5:** đủ 12 sản phẩm ngày, hai checkpoint đạt và capstone đạt.

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY13-TenNhom-IncidentAssurance`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Ba mốc:

```bash
python3 -m labkit --truoc-buoi   # trước 12:00 ngày học: chu trình 3, gói vận hành, slide
python3 -m labkit                # cuối Lab 13
python3 -m labkit --capstone     # trước 23:59: bản cuối sau bảo vệ
python3 -m labkit --cong-nghe    # trước 23:59: năm bài công nghệ bảo đảm
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai diễn tập       CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên, trace.html, đồng hồ Lab 13 (mở bằng trình duyệt), tro-choi/ (game)
docs/handouts/       hướng dẫn Lab 13, phiếu ra lớp và bài về nhà, bảo vệ capstone (phiếu chấm, phiếu đồng đẳng), công nghệ bảo đảm, hạ tầng Track 2
du-lieu/             nhật ký trợ lý 446 lượt, nhật ký thay đổi, kho tri thức, hai cấu hình c6 và c7, bốn báo cáo sự cố,
                     hợp đồng mẫu, danh mục điều khoản, vai trò, bản tóm tắt, tinh-huong/ (năm bước diễn tập)
ngay-13/             phan-loai-su-co.csv, dieu-khoan-thieu.csv, kpi.csv, dien-tap.md, che-do-an-toan.txt, hanh-dong.csv, lab-13.md,
                     cong-nghe.csv (kết quả năm bài công nghệ)
cong-nghe/           năm bài có TODO: quet_pii.py · kho_phien.py · kiem_hoi_quy.py · niem_phong.py · kiem_bom.py
                     và bộ tự chấm kiem_cong_nghe.py (không sửa)
capstone/            van-hanh/so-tay-su-co.md · kpi.csv · lo-trinh.csv · lo-trinh.md · charter-v0.md
                     bao-ve/bao-ve.md (ba chỗ không khớp, kịch bản 7′, hỏi đáp) · slide đã khóa
scripts/             _tro_ly.py (trợ lý mô phỏng) · tra_nhat_ky.py · dien_tap.py · kiem_chan.py · xuat_trace.py · kiem_*.py (soát bài)
                     tro_choi.py (game Ca trực 72 giờ) · tao_giong.py (dựng lại giọng đọc, cần VieNeu-TTS)
ha-tang/             tùy chọn, cần Docker: OTel Collector + Jaeger (H1), Presidio (H2), mẫu CI (H3) · kiem_ha_tang.py (không sửa)
labkit/              python3 -m labkit [--truoc-buoi | --capstone | --cong-nghe]
ket-qua/             danh sách lượt lộ và kết quả thử khoanh vùng do script ghi ra (đẩy lên cùng bài)
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `số lượt lộ nhóm ghi 1, nhật ký cho 12` | nhóm tin lời kể ở bước 2 | chạy `python3 scripts/tra_nhat_ky.py --lo` |
| `thử lại vẫn lộ 12/12 câu` | chưa sửa `che-do-an-toan.txt` | đổi `trang_thai`, chạy lại `kiem_chan.py` |
| `ket-qua/kiem-chan.csv không khớp` | sửa cấu hình sau lần thử cuối | chạy lại `python3 scripts/kiem_chan.py` |
| `hạn chót nhóm ghi …` | tính 72 giờ từ sai mốc | mốc là lúc phát hiện: 09:00 ngày 14/01 |
| `… không làm chỉ huy sự cố được` | chọn nhóm phát triển hay nhà cung cấp | xem cột `vai_trong_su_co` của `du-lieu/vai-tro.csv` |
| `hạn ghi dạng ngày/tháng/năm` | hạn trong `hanh-dong.csv` sai dạng | ví dụ `28/01/2027` |

</details>

## Ghi công

Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (Điều 23) và Nghị định 356/2025/NĐ-CP. NIST SP 800-61 (xử lý sự cố). ISO/IEC 42001:2023. AI Incident Database (sự cố 634, Arup). Moffatt v. Air Canada, 2024 BCCRT 149. DAMA-DMBOK (mức trưởng thành). Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day13**. Form không yêu cầu email, họ tên hoặc MSSV.
