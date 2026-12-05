# Bộ kiểm thử Hộp đen hợp nhất — V2-147 (`GroupedSelectMultiple.optgroups`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_147_GroupedSelectMultiple_optgroups.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.choices` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `len(choices)` = 0 (biên dưới), 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value & self.allow_multiple_selected`, ``value` & `self.allow_multiple_selected``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.choices` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng [] → trả về []; P2: có choice_value=None → option_value="", group=None; P3: choice_value không có .instance → group=None; P4: choice_value có .instance và group_by trả về cùng nhóm / khác nhóm / None | — | số phần tử `len(choices)` = 0 (biên dưới), 1, 2 |
| `value & self.allow_multiple_selected` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: không có mục nào khớp value → mọi selected=False; P2: nhiều mục khớp, allow_multiple_selected=True → tất cả khớp có selected=True; P3: nhiều mục khớp, allow_multiple_selected=False → chỉ mục khớp đầu tiên có selected=True | — | kiểu bool – không có biên |
| ``value` & `self.allow_multiple_selected`` | bool | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-147-BB-01` | Phân hoạch | choices: P1 (rỗng) | self.choices = [] | optgroups("tracks", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-02` | Phân hoạch | choices: P2 (choice_value=None), P3 (không có .instance) | choices=[(None, "---"), ("1", "Plain")], value=[""] | optgroups("tracks", [""]) | 1 nhóm (None, [opt0, opt1], 0): opt0 có value="", selected=True, subindex=0; opt1 có value="1", selected=False, subindex=1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-03` | Phân hoạch | choices: P4 (có .instance, 2 nhóm); allow_multiple_selected: P2 (True) | 3 lựa chọn: A1 ("G1"), A2 ("G1"), B1 ("G2"); value=["1", "2", "3"], allow_multiple_selected=True | optgroups("tracks", ["1", "2", "3"], attrs={"class": "x"}) | 2 nhóm: ("G1", [optA1, optA2], 0) và ("G2", [optB1], 1); cả 3 đều selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-04` | Phân hoạch | choices: P4; allow_multiple_selected: P3 (False) | 2 lựa chọn cùng nhóm "G1" có giá trị "1", "2"; value=["1", "2"], allow_multiple_selected=False | optgroups("tracks", ["1", "2"]) | 1 nhóm ("G1", [opt1, opt2], 0): opt1.selected is True, opt2.selected is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-05` | Phân hoạch | choices: P4 (group_by trả về None); value: P1 (không khớp) | 1 lựa chọn có .instance nhưng group_by trả về None; value=["99"] | optgroups("tracks", ["99"]) | 1 nhóm (None, [opt], 0) với selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-06` | Biên | len(choices) = 0 (min, vòng lặp 0 lần) | self.choices = [] | optgroups("f", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-07` | Cận biên | len(choices) = 1 (min+1, vòng lặp 1 lần) | 1 lựa chọn thuộc nhóm "G1" | optgroups("f", ["1"]) | Trả về 1 nhóm ("G1", [opt0], 0) với subindex=0, selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-08` | Cận biên | len(choices) = 2 (min+2, 2 lựa chọn khác nhóm) | 2 lựa chọn khác nhóm "G1" và "G2" | optgroups("f", []) | Trả về 2 nhóm với group_index là 0 và 1 | Đúng như kết quả mong đợi | **Pass** |
