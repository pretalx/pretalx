# V2-260 · `MultiChoiceFilter.get_widget` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 255–266)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_260_MultiChoiceFilter_get_widget.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.choices``, ``self.with_counts``, ``self.label``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.choices``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.with_counts` | P1: `True` → `SelectMultipleWithCount` kèm `CountableOption`; P2: `False` → `EnhancedSelectMultiple` | không có | `bool` – không có biên |
| `self.label` | P1: chuỗi không rỗng → `attrs["title"] = str(label)`; P2: `None` hoặc `""` → `attrs["title"] = ""` | không có | không có biên số – chỉ phân hoạch |
| `self.choices` | P1: danh sách rỗng `[]`; P2: danh sách có lựa chọn với `count > 0`; P3: danh sách có lựa chọn với `count = None` (chuyển thành `0` khi `with_counts=True`) | không có | `len(self.choices)`: 0 (biên dưới), 1 (cận biên dưới); `choice.count`: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-260-BB-01 | `with_counts`: P1; `label`: P1; `choices`: P2 | `self._colors() -> "color"` | `with_counts=True, label="Track", choices=[FilterChoice("t1", "Main", count=5)]` | Trả về `SelectMultipleWithCount`, `attrs={"title": "Track", "data-deferred": "true"}`, `widget.choices == [("t1", CountableOption("Main", 5))]` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-02 | `with_counts`: P1; `label`: P2; `choices`: P3 | `self._colors() -> None` | `with_counts=True, label=None, choices=[FilterChoice("t2", "Other", count=None)]` | Trả về `SelectMultipleWithCount`, `attrs["title"] == ""`, `widget.choices[0][1].count == 0` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-03 | `with_counts`: P2; `label`: P1; `choices`: P2 | `self._colors() -> None` | `with_counts=False, label="State", choices=[FilterChoice("acc", "Accepted", count=3)]` | Trả về `EnhancedSelectMultiple`, `attrs={"title": "State", "data-deferred": "true"}`, `widget.choices == [("acc", "Accepted")]` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-04 | `with_counts`: P2; `label`: P2; `choices`: P1 | `self._colors() -> None` | `with_counts=False, label="", choices=[]` | Trả về `EnhancedSelectMultiple`, `attrs["title"] == ""`, `widget.choices == []` | Đúng như kết quả mong đợi | Pass |
