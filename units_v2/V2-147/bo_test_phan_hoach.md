# V2-147 · `GroupedSelectMultiple.optgroups` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 360–391)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_147_GroupedSelectMultiple_optgroups.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.choices``, ``value` & `self.allow_multiple_selected``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.choices``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.choices` | P1: rỗng `[]` → trả về `[]`; P2: có `choice_value=None` → `option_value=""`, `group=None`; P3: `choice_value` không có `.instance` → `group=None`; P4: `choice_value` có `.instance` và `group_by` trả về cùng nhóm / khác nhóm / `None` | — | số phần tử `len(choices)` = 0 (biên dưới), 1, 2 |
| `value` & `self.allow_multiple_selected` | P1: không có mục nào khớp `value` → mọi `selected=False`; P2: nhiều mục khớp, `allow_multiple_selected=True` → tất cả khớp có `selected=True`; P3: nhiều mục khớp, `allow_multiple_selected=False` → chỉ mục khớp đầu tiên có `selected=True` | — | kiểu `bool` – không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-147-BB-01 | `choices`: P1 (rỗng) | `self.choices = []` | `optgroups("tracks", [])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-02 | `choices`: P2 (`choice_value=None`), P3 (không có `.instance`) | `choices=[(None, "---"), ("1", "Plain")]`, `value=[""]` | `optgroups("tracks", [""])` | 1 nhóm `(None, [opt0, opt1], 0)`: `opt0` có `value=""`, `selected=True`, `subindex=0`; `opt1` có `value="1"`, `selected=False`, `subindex=1` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-03 | `choices`: P4 (có `.instance`, 2 nhóm); `allow_multiple_selected`: P2 (`True`) | 3 lựa chọn: A1 (nhóm `"G1"`), A2 (nhóm `"G1"`), B1 (nhóm `"G2"`); `value=["1", "2", "3"]`, `allow_multiple_selected=True` | `optgroups("tracks", ["1", "2", "3"], attrs={"class": "x"})` | 2 nhóm: `("G1", [optA1, optA2], 0)` và `("G2", [optB1], 1)`; cả 3 đều `selected=True`; `subindex` là `0, 1` và `0` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-04 | `choices`: P4; `allow_multiple_selected`: P3 (`False`) | 2 lựa chọn cùng nhóm `"G1"` có giá trị `"1"`, `"2"`; `value=["1", "2"]`, `allow_multiple_selected=False` | `optgroups("tracks", ["1", "2"])` | 1 nhóm `("G1", [opt1, opt2], 0)`: `opt1.selected is True`, `opt2.selected is False` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-05 | `choices`: P4 (`group_by` trả về `None`); `value`: P1 (không khớp) | 1 lựa chọn có `.instance` nhưng `group_by` trả về `None`; `value=["99"]` | `optgroups("tracks", ["99"])` | 1 nhóm `(None, [opt], 0)` với `selected=False` | Đúng như kết quả mong đợi | Pass |
