# Bộ kiểm thử Hộp đen hợp nhất — V2-040 (`User.get_events_with_any_permission`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_040_User_get_events_with_any_permission.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.teams (khi đã prefetch 'teams')` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số team: 0, 1; số event mỗi team: 0, 1.
  - ``self.teams` (khi đã prefetch `"teams"`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số team: `0`, `1`; số event mỗi team: `0`, `1`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.is_administrator`, `'teams' trong self._prefetched_objects_cache`, ``"teams"` trong `self._prefetched_objects_cache``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.is_administrator` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: True (trả về Event.objects.all()); P2: False | — | Không có biên số – chỉ phân hoạch |
| `'teams' trong self._prefetched_objects_cache` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có 'teams' (duyệt trong bộ nhớ); P2: không có 'teams' (truy vấn DB Event.objects.filter(...)) | — | không có biên số |
| `self.teams (khi đã prefetch 'teams')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng; P2: chứa team all_events=True; P3: chứa team all_events=False; P4: hỗn hợp có event trùng pk (khử trùng lặp) | — | số team: 0, 1; số event mỗi team: 0, 1 |
| ``self.teams` (khi đã prefetch `"teams"`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số team: `0`, `1`; số event mỗi team: `0`, `1` |
| ``"teams"` trong `self._prefetched_objects_cache`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-040-BB-01` | Phân hoạch | is_administrator: P1 | self.is_administrator = True | get_events_with_any_permission() | Trả về kết quả của Event.objects.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-02` | Phân hoạch | is_administrator: P2; prefetch: P2 | Không có _prefetched_objects_cache | get_events_with_any_permission() | Trả về kết quả của Event.objects.filter(Q(...) \| Q(...)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-03` | Phân hoạch | is_administrator: P2; prefetch: P1; teams: P1 | _prefetched_objects_cache = {'teams': []}, teams = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-04` | Phân hoạch | is_administrator: P2; prefetch: P1; teams: P2 | 1 team all_events=True với organiser.events = [ev1, ev2] | get_events_with_any_permission() | list(result) == [ev1, ev2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-05` | Phân hoạch | is_administrator: P2; prefetch: P1; teams: P3 | 1 team all_events=False với limit_events = [ev3] | get_events_with_any_permission() | list(result) == [ev3] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-06` | Phân hoạch | is_administrator: P2; prefetch: P1; teams: P4 | 2 team: all_events=True ([ev1]) và all_events=False ([ev1, ev2]) | get_events_with_any_permission() | Khử trùng lặp theo pk, trả về [ev1, ev2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-07` | Biên | len(teams) = 0 (min) | _prefetched_objects_cache = {'teams': []}, teams = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-08` | Cận biên | len(teams) = 1, len(organiser.events) = 0 | 1 team all_events=True, organiser.events = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-09` | Cận biên | len(teams) = 1, len(organiser.events) = 1 | 1 team all_events=True, organiser.events = [ev1] | get_events_with_any_permission() | list(result) == [ev1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-10` | Biên | len(teams) = 1, len(limit_events) = 0 | 1 team all_events=False, limit_events = [] | get_events_with_any_permission() | list(result) == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-040-BB-11` | Cận biên | len(teams) = 1, len(limit_events) = 1 | 1 team all_events=False, limit_events = [ev1] | get_events_with_any_permission() | list(result) == [ev1] | Đúng như kết quả mong đợi | **Pass** |
