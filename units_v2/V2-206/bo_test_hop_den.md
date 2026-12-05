# Bộ kiểm thử Hộp đen hợp nhất — V2-206 (`SpeakerList.get_queryset`)

- **File nguồn:** `src/pretalx/agenda/views/speaker.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_206_SpeakerList_get_queryset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.request.GET.get('q')` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: độ dài q: 0 (''), 1 ('a').
  - `self.request.GET.get("q")` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `q`: 0 (`""`), 1 (`"a"`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.GET.get('q')` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không có hoặc rỗng (None/'') → không lọc thêm; P2: chuỗi khác rỗng → lọc effective_name__icontains=query | không có | độ dài q: 0 (''), 1 ('a') |
| `self.request.GET.get("q")` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `q`: 0 (`""`), 1 (`"a"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-206-BB-01` | Phân hoạch | q: P1 (không có) | self.request.GET = {} | SpeakerList.get_queryset(view) | Trả về qs đã order_by + prefetch_related, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-02` | Phân hoạch | q: P2 (khác rỗng) | self.request.GET = {'q': 'alice'} | SpeakerList.get_queryset(view) | Gọi qs.filter(effective_name__icontains='alice') và trả về qs đã lọc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-03` | Biên | len(q) = 0 ('') | self.request.GET = {'q': ''} | SpeakerList.get_queryset(view) | Không gọi filter; trả về queryset gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-04` | Cận biên | len(q) = 1 ('a') | self.request.GET = {'q': 'a'} | SpeakerList.get_queryset(view) | Gọi filter(effective_name__icontains='a') và trả về queryset đã lọc | Đúng như kết quả mong đợi | **Pass** |
