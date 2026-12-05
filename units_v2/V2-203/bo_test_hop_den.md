# Bộ kiểm thử Hộp đen hợp nhất — V2-203 (`ScheduleMixin.dispatch`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_203_ScheduleMixin_dispatch.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `request.GET.get('version')` — Kiểu/bước: `domain / object (phân hoạch)`, `nom`: `giá trị hợp lệ mặc định (xem Precondition)`, Biên & cận biên: độ dài version: 0 (''), 1 ('1').
  - `request.GET.get("version")` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `version`: 0 (`""`), 1 (`"1"`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.GET.get('version')` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: không có hoặc rỗng (None/'') → gọi super().dispatch; P2: chuỗi khác rỗng và reverse thành công → HttpResponsePermanentRedirect (301) | P3: chuỗi khác rỗng nhưng reverse ném NoReverseMatch → Http404 | độ dài version: 0 (''), 1 ('1') |
| `request.GET.get("version")` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `version`: 0 (`""`), 1 (`"1"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-203-BB-01` | Phân hoạch | version: P1 (không có) | request.GET = {} | view.dispatch(request, event='conf') | Trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-02` | Phân hoạch | version: P2 (có version hợp lệ) | request.GET = {'version': '1.0'}, reverse trả về '/conf/schedule/v/1.0/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1.0/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-03` | Phân hoạch | version: P3 (NoReverseMatch) | request.GET = {'version': 'bad'}, reverse ném NoReverseMatch | view.dispatch(request, event='conf') | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-04` | Biên | len(version) = 0 ('') | request.GET = {'version': ''} | view.dispatch(request, event='conf') | Không redirect; trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-05` | Cận biên | len(version) = 1 ('1') | request.GET = {'version': '1'}, reverse trả về '/conf/schedule/v/1/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1/' | Đúng như kết quả mong đợi | **Pass** |
