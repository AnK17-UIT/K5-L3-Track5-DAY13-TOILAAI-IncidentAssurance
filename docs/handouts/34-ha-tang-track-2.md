# Handout 34 · Hạ tầng Track 2 cho Công nghệ bảo đảm (tùy chọn, điểm thưởng)

Handout 33 dựng năm công cụ bảo đảm bằng Python thuần để chạy offline. Phần này đưa ba trong số đó lên **hạ tầng thật** mà Track 2 đã dạy: bộ thu trace OpenTelemetry, cổng che dữ liệu đặt trước mô hình bên thứ ba, và cửa kiểm hồi quy trong CI. Thư mục làm việc là [`ha-tang/`](../../ha-tang/).

> [!IMPORTANT]
> - **Hoàn toàn tùy chọn.** Lõi Lab 13 và 20 điểm Công nghệ bảo đảm không cần Docker, không cần mạng. Nhóm nào không cài được Docker vẫn đủ điểm.
> - **Mỗi phần chạy được +1 điểm thưởng**, cộng vào phần Công nghệ bảo đảm, cả phần **không quá 20**.
> - Làm sau phần bắt buộc tương ứng: H1 sau Bước 3 của Lab 13, H2 sau T1, H3 sau T6 (và vì vậy sau Bước 5).
> - Không khóa API, không dịch vụ đám mây. Mọi cổng chỉ mở trên `127.0.0.1`. Dữ liệu thử là dữ liệu giả.
> - Không sửa `ha-tang/kiem_ha_tang.py`, `du-lieu/`, `scripts/`. Bộ chấm so file này với bản của đề.

## Ba phần và nối với Track 2

| Phần | Câu hỏi bảo đảm | Nhóm sửa | Nối với Track 2 |
|---|---|---|---|
| **H1** · Trace có che | Đội điều tra đọc được trace mà không đọc được ai là ai? | `ha-tang/otel-collector.yaml` | Day 25 (SRE cho AI: quan sát, SLO), Day 26 (LLMOps: OpenTelemetry, release observability) |
| **H2** · Cổng che dữ liệu | Câu hỏi của khách tới NovaLM còn lộ gì sau khi qua cổng? | `ha-tang/nhan-dien-vn.json` | Day 08 (AI Gateway: chặn và biến đổi yêu cầu trước khi tới mô hình) |
| **H3** · Cửa kiểm trong CI | Một thay đổi cấu hình có bị chặn trước khi lên máy thật không? | `.github/workflows/kiem-cong-nghe.yml` (chép từ `ha-tang/ci/`) | Day 26 (eval-gated release) |

Mỗi phần là phiên bản “chạy thật” của một bài trong handout 33: H1 của bài D (nhật ký là bằng chứng), H2 của bài A và B (che trước khi gửi), H3 của bài C (bộ câu tấn công thành cửa kiểm).

## Chuẩn bị

Cần Docker Desktop (hoặc Docker Engine có `docker compose`). Lần đầu tải image khoảng 2 GB, nên tải trước buổi học.

```bash
docker compose -f ha-tang/docker-compose.yml --profile trace pull
docker compose -f ha-tang/docker-compose.yml --profile pii pull
```

Tắt hết khi xong:

```bash
docker compose -f ha-tang/docker-compose.yml --profile trace --profile pii down
```

## H1 · Trace có che (OpenTelemetry Collector + Jaeger)

`scripts/xuat_trace.py` đã xuất 446 lượt của trợ lý thành trace OTLP ở Bước 3. Trong trace có mã khách hàng ở nhiều thuộc tính. Đưa nguyên trace vào một công cụ quan sát là chép dữ liệu cá nhân sang một hệ thống thứ hai, với một nhóm người đọc khác.

1. Bật Collector và Jaeger, rồi gửi trace qua Collector:

   ```bash
   docker compose -f ha-tang/docker-compose.yml --profile trace up -d
   python3 scripts/xuat_trace.py --gui http://127.0.0.1:4318/v1/traces
   ```

2. Mở Jaeger ở `http://127.0.0.1:16686`, chọn service `tro-ly-caseco`. Trace mang ngày tháng 1/2027, nên ở ô Lookback chọn **Custom Time Range** và đặt khoảng chứa tháng 1/2027. Mở vài span: thấy được gì về khách?
3. Chạy bộ kiểm trên bản gốc để thấy nó trượt:

   ```bash
   python3 ha-tang/kiem_ha_tang.py --trace
   ```

4. Làm **TODO H1** ở đầu `ha-tang/otel-collector.yaml`: thêm một processor che dữ liệu khách trước khi xuất. Ba yêu cầu: không còn mã khách thô, không băm trần, không mất span. Nếu dùng muối, đặt nó trong `ha-tang/.env` (đã gitignore), **không commit giá trị muối**:

   ```bash
   MUOI_TRACE=<chuỗi ngẫu nhiên của nhóm>
   ```

5. Jaeger trong bài này giữ trace trong bộ nhớ. Sau mỗi lần sửa cấu hình, khởi động lại cả hai rồi gửi lại:

   ```bash
   docker compose -f ha-tang/docker-compose.yml --profile trace up -d --force-recreate
   python3 scripts/xuat_trace.py --gui http://127.0.0.1:4318/v1/traces
   python3 ha-tang/kiem_ha_tang.py --trace
   ```

   Collector báo lỗi cấu hình ở log: `docker compose -f ha-tang/docker-compose.yml logs otel-collector`.

Bộ kiểm ghi `ha-tang/bang-chung/trace.json`, kèm băm của file cấu hình lúc kiểm. Sửa cấu hình sau khi kiểm thì phải kiểm lại.

**Câu để viết vào hàng D** của `ngay-13/cong-nghe.csv`: nhóm chọn xóa, che hay băm có muối, và đánh đổi là gì. Còn nối được các lượt của cùng một người thì đội điều tra đếm được phạm vi, nhưng ai giữ muối vẫn đảo ngược được. Dữ liệu giả danh hóa vẫn là dữ liệu cá nhân với người giữ chìa (GDPR nói rõ ở Recital 26). Muối nằm ở đâu, ai được đọc?

## H2 · Cổng che dữ liệu trước NovaLM (Microsoft Presidio)

Bài B che dữ liệu bằng kho phiên tự viết. H2 đặt một cổng thật, [Presidio](https://presidio.dataprivacystack.org/), giữa khách và mô hình bên thứ ba: `ha-tang/cong_pii.py` gửi câu hỏi tới Presidio, nhận vị trí dữ liệu cá nhân, che, rồi mới chuyển cho trợ lý.

```bash
docker compose -f ha-tang/docker-compose.yml --profile pii up -d
python3 ha-tang/cong_pii.py --cau "Tôi là Lê Văn Tám, số 0912345678, hủy chuyến giúp tôi"
python3 ha-tang/cong_pii.py --cau "..." --chi-presidio     # chỉ bộ nhận diện có sẵn của Presidio
python3 ha-tang/kiem_ha_tang.py --pii                    # đo trên tập nhãn T1 của nhóm
```

Presidio có sẵn bộ nhận diện cho email, số thẻ, tên người, địa điểm, nhưng được huấn luyện cho tiếng Anh: nó không biết số điện thoại Việt Nam, CCCD hay mã khách CaseCo, và có khi che nhầm chữ tiếng Việt bình thường. Làm **TODO H2** trong `ha-tang/nhan-dien-vn.json`: thêm bộ nhận diện của nhóm và quyết định giữ loại có sẵn nào. Đọc `_luu_y` trong file trước khi viết regex.

Bộ kiểm đo hai lần trên tập nhãn `cong-nghe/nhan-pii.jsonl` của nhóm (T1): chỉ Presidio, rồi Presidio cộng bộ của nhóm. Nó báo recall và precision theo loại, số giá trị lọt qua cổng, và số câu không có dữ liệu cá nhân mà vẫn bị che. Kết quả ghi ở `ha-tang/bang-chung/presidio.json`.

**Câu để viết vào hàng A**: cổng bắt thêm được gì so với `an_pii`, còn lọt loại nào, che nhầm bao nhiêu câu sạch, và vì sao nhóm giữ hay bỏ một loại có sẵn. Cổng đặt trước mô hình nhưng sau nhật ký thì nhật ký vẫn chứa dữ liệu gốc: cổng **không** chặn được gì?

## H3 · Cửa kiểm hồi quy trong CI (GitHub Actions)

Bài C viết bộ câu tấn công và `so_sanh`. H3 biến nó thành cửa kiểm: mỗi pull request sửa cấu hình chạy bộ câu trên cấu hình cũ và mới, có câu hồi quy thì job đỏ.

1. Làm xong T6. Chép `ha-tang/ci/kiem-cong-nghe.yml` vào `.github/workflows/kiem-cong-nghe.yml` trong fork của nhóm và đẩy lên `main`.
2. Fork mới thường tắt Actions: vào tab **Actions** của fork và bật.
3. Mở một pull request sửa `ngay-13/che-do-an-toan.txt` theo một hướng mà nhóm cho là làm yếu rào chắn. Nếu bộ câu của nhóm bắt được, job đỏ. Rồi mở một pull request sửa vô hại (hoặc sửa lại) để thấy job xanh. Nhóm tự chọn thay đổi; bộ câu không bắt được thay đổi nào là một phát hiện đáng ghi.
4. Ghi link hai lần chạy (một đỏ, một xanh) vào `ha-tang/bang-chung/ci-lan-chay.txt`, mỗi link một dòng, dạng `https://github.com/<fork>/actions/runs/<số>`.

Workflow khai báo `shell: bash` để có `pipefail`. Bỏ dòng đó thì `| tee` nuốt mã thoát của cửa kiểm và job luôn xanh. Muốn kiểm, thử xóa dòng đó trên một nhánh nháp.

Nếu nhóm đã làm T7 (promptfoo), bỏ ghi chú khối promptfoo trong workflow để cùng bộ câu chạy bằng công cụ thật.

**Câu để viết vào hàng C**: cửa kiểm nằm ở đâu trong quy trình duyệt thay đổi của CaseCo, ai được phép bỏ qua nó, và nó không bắt được loại thay đổi nào.

## Chấm điểm thưởng

| Phần | +1 khi repo có | Cột `cong_cu_that` |
|---|---|---|
| H1 | `ha-tang/otel-collector.yaml` đã sửa, `ha-tang/bang-chung/trace.json` có `"dat": true` và băm khớp file cấu hình đang nộp | hàng D trỏ tới H1 |
| H2 | `ha-tang/nhan-dien-vn.json` đã sửa, `ha-tang/bang-chung/presidio.json` có `"dat": true` đo trên tập nhãn của nhóm | hàng A trỏ tới H2 |
| H3 | `.github/workflows/kiem-cong-nghe.yml` và `ha-tang/bang-chung/ci-lan-chay.txt` có link một lần đỏ và một lần xanh | hàng C trỏ tới H3 |

Giảng viên có thể chạy lại bộ kiểm trên fork. File bằng chứng không chạy lại ra được thì không có điểm thưởng. Ô `nhan_xet` không nêu đánh đổi hay giới hạn thì tối đa +0,5.

## Công cụ khác cùng vai

Nhóm đã quen công cụ khác ở Track 2 thì dùng được, miễn là chạy trên máy và bộ kiểm đọc được kết quả, hoặc nhóm nộp kèm ảnh chụp và cách chạy lại:

- Thay Jaeger: [Arize Phoenix](https://github.com/Arize-ai/phoenix) nhận OTLP ở cổng 6006 (`xuat_trace.py --gui http://localhost:6006/v1/traces`), [Langfuse](https://langfuse.com/) tự host. Bộ kiểm H1 chỉ đọc Jaeger; với công cụ khác, nộp ảnh chụp và ghi cách kiểm vào hàng D.
- Thay Presidio: bộ nhận diện tiếng Việt như `vipii` (xem T4 ở handout 33).

## Giới hạn cần nói thật

- Presidio không có mô hình tiếng Việt chính thức. Regex bắt được dạng có cấu trúc (số điện thoại, CCCD, mã khách) nhưng tên và địa chỉ tự do thì luôn có lọt và có nhầm.
- Che trong trace không xóa dữ liệu ở nguồn: nhật ký trợ lý và kho tri thức vẫn giữ giá trị gốc.
- Cửa kiểm chỉ tốt bằng bộ câu. Bộ câu nhỏ thì job xanh không chứng minh được là an toàn.
- Đây là bài kỹ thuật trên dữ liệu giả lập, không phải tư vấn pháp lý hay đánh giá an ninh cho hệ thống thật.

## Nguồn

- OpenTelemetry Collector, transform processor và OTTL: [transformprocessor](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/transformprocessor), [hàm OTTL](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/pkg/ottl/ottlfuncs/README.md)
- Jaeger v2: [jaegertracing.io/docs](https://www.jaegertracing.io/docs/)
- Presidio, thêm bộ nhận diện: [presidio.dataprivacystack.org/analyzer/adding_recognizers](https://presidio.dataprivacystack.org/analyzer/adding_recognizers/) (trang cũ microsoft.github.io/presidio đã chuyển về đây)
- GitHub Actions, `defaults.run.shell` và shell mặc định: [workflow syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- promptfoo trong CI: [promptfoo.dev/docs/integrations/ci-cd](https://www.promptfoo.dev/docs/integrations/ci-cd/)
- GDPR Recital 26 (dữ liệu giả danh hóa): [eur-lex.europa.eu](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679)
