# V2-119 · `FontSelect.create_option` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 130–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_119_FontSelect_create_option.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``, ``self.fonts[value]` (khi `value` thuộc `self.fonts`)`, ``self.default_font``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: chuỗi khác rỗng thuộc `self.fonts`; P2: chuỗi khác rỗng không thuộc `self.fonts`; P3: rỗng `""` hoặc `None` | — | không có biên số – chỉ phân hoạch |
| `self.fonts[value]` (khi `value` thuộc `self.fonts`) | P1: có `"sample"` khác rỗng → gán `data-font-family` và `data-font-sample`; P2: không có `"sample"` hoặc `"sample" == ""` → chỉ gán `data-font-family` | — | không có biên số – chỉ phân hoạch |
| `self.default_font` | P1: khác rỗng (áp dụng khi `not value`); P2: `None` hoặc `""` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-119-BB-01 | value: P1; self.fonts[value]: P1 | `fonts={"Inter": {"sample": "AaBb"}}` | `create_option("font", "Inter", "Inter", False, 0)` | `attrs["data-font-family"] == "Inter"` và `attrs["data-font-sample"] == "AaBb"` | Đúng như kết quả mong đợi | Pass |
| V2-119-BB-02 | value: P1; self.fonts[value]: P2 | `fonts={"Roboto": {"sample": ""}}` | `create_option("font", "Roboto", "Roboto", False, 1)` | `attrs["data-font-family"] == "Roboto"`, không có `"data-font-sample"` | Đúng như kết quả mong đợi | Pass |
| V2-119-BB-03 | value: P2; self.default_font: P1 | `fonts={"Inter": {}}`, `default_font="Titillium"` | `create_option("font", "Unknown", "Unknown", False, 2)` | Không thêm `data-font-family` và `data-font-sample` | Đúng như kết quả mong đợi | Pass |
| V2-119-BB-04 | value: P3; self.default_font: P1 | `fonts={}`, `default_font="Titillium"` | `create_option("font", "", "Default", True, 0)` | `attrs["data-font-family"] == "Titillium"`, không có `"data-font-sample"` | Đúng như kết quả mong đợi | Pass |
| V2-119-BB-05 | value: P3; self.default_font: P2 | `fonts={}`, `default_font=None` | `create_option("font", "", "Default", False, 0)` | Không thêm `data-font-family` và `data-font-sample` | Đúng như kết quả mong đợi | Pass |
