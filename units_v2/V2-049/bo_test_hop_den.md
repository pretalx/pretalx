# Bộ kiểm thử Hộp đen hợp nhất — V2-049 (`AvailabilitiesField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_049_AvailabilitiesField_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `list` availability (0, 1, 2); độ dài chuỗi rỗng `""` (0).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.required`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: list hợp lệ (tự bọc thành {"availabilities": value} rồi json.dumps); P2: dict hợp lệ (chuyển qua json.dumps); P3: str JSON hợp lệ; P4: rỗng (""/None) khi required=False → [] | P5: danh sách rỗng khi required=True → ValidationError(code="required_availability"); P6: dữ liệu không hợp lệ làm _validate_availability ném ValidationError | độ dài `list` availability (0, 1, 2); độ dài chuỗi rỗng `""` (0) |
| `self.required` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-049-BB-01` | Phân hoạch | value: P1; required: P2 | event.id=5, _parse và _validate hợp lệ | value=[{"start": "s1", "end": "e1"}] | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-02` | Phân hoạch | value: P2; required: P1 | event.id=5 | value={"availabilities": [{"start": "s1", "end": "e1"}]} | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-03` | Phân hoạch | value: P3; required: P1 | event.id=5 | value='{"availabilities": [{"start": "s1", "end": "e1"}]}' | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-04` | Phân hoạch | value: P4; required: P1 | required=False | value="" | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-05` | Phân hoạch | value: P5; required: P2 | required=True | value=[] | Ném ValidationError với code="required_availability" | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-06` | Phân hoạch | value: P6; required: P1 | _validate_availability ném ValidationError("bad") | value=[{"bad": 1}] | Ném ValidationError("bad") | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-07` | Biên | value là list độ dài 0 ([]), required=False | required=False | value=[] | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-08` | Biên | value là list độ dài 0 ([]), required=True | required=True | value=[] | Ném ValidationError (code="required_availability") | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-09` | Cận biên | value là list độ dài 1 | required=True | value=[{"start": "s1", "end": "e1"}] | Trả về 1 Availability | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-10` | Cận biên | value là list độ dài 2 | required=True | value=[{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}] | Trả về 2 Availability | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-11` | Biên | value là chuỗi rỗng "" (độ dài 0), required=False | required=False | value="" | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
