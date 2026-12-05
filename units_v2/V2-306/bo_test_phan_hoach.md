# V2-306 · `WriteSessionMailForm.speaker_only_recipients` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``cleaned_data["speakers"]``, ``cleaned_data["submissions"]``, ``self.cleaned_data``, ``self.has_filters``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``cleaned_data["speakers"]``, ``cleaned_data["submissions"]``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cleaned_data` | P1: không tồn tại / `None` / `{}` → `False`; P2: dict hợp lệ có dữ liệu | không có | không có biên số – chỉ phân hoạch |
| `cleaned_data["speakers"]` | P1: rỗng / thiếu khóa → `False`; P2: không rỗng (≥ 1 speaker) → kiểm tra tiếp submission recipients | không có | `len(speakers)`: 0 (biên rỗng), 1 (cận biên) |
| `cleaned_data["submissions"]` | P1: rỗng / thiếu khóa; P2: không rỗng (≥ 1 submission) → `False` | không có | `len(submissions)`: 0 (biên rỗng), 1 (cận biên) |
| `self.has_filters` | P1: `False`; P2: `True` → `False` | không có | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-306-BB-01 | `cleaned_data`: P1 (không có thuộc tính) | `self` không có `cleaned_data`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-02 | `cleaned_data`: P2; `speakers`: P1 (rỗng) | `cleaned_data={"speakers": [], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-03 | `cleaned_data`: P2; `speakers`: P2; `submissions`: P1; `has_filters`: P1 | `cleaned_data={"speakers": ["s1"], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-04 | `cleaned_data`: P2; `speakers`: P2; `submissions`: P2; `has_filters`: P1 | `cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-05 | `cleaned_data`: P2; `speakers`: P2; `submissions`: P1; `has_filters`: P2 | `cleaned_data={"speakers": ["s1"], "submissions": []}`, `has_filters=True` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
