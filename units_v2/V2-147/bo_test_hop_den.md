# Kiểm thử Hộp đen hợp nhất — V2-147 (`GroupedSelectMultiple.optgroups`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_147_GroupedSelectMultiple_optgroups.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.choices | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số phần tử `len(choices)` = 0 (biên dưới), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Value & self.allow_multiple_selected.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.choices | P1: rỗng [] → trả về []; P2: có choice_value=None → option_value="", group=None; P3: choice_value không có .instance → group=None; P4: choice_value có .instance và group_by trả về cùng nhóm / khác nhóm / None | — |
| Value & self.allow_multiple_selected | P1: không có mục nào khớp value → mọi selected=False; P2: nhiều mục khớp, allow_multiple_selected=True → tất cả khớp có selected=True; P3: nhiều mục khớp, allow_multiple_selected=False → chỉ mục khớp đầu tiên có selected=True | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-147-BB-01` | Phân hoạch | choices: P1 (rỗng) | self.choices = [] | optgroups("tracks", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-02` | Phân hoạch | choices: P2 (choice_value=None), P3 (không có .instance) | choices=[(None, "---"), ("1", "Plain")], value=[""] | optgroups("tracks", [""]) | 1 nhóm (None, [opt0, opt1], 0): opt0 có value="", selected=True, subindex=0; opt1 có value="1", selected=False, subindex=1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-03` | Phân hoạch | choices: P4 (có .instance, 2 nhóm); allow_multiple_selected: P2 (True) | 3 lựa chọn: A1 ("G1"), A2 ("G1"), B1 ("G2"); value=["1", "2", "3"], allow_multiple_selected=True | optgroups("tracks", ["1", "2", "3"], attrs={"class": "x"}) | 2 nhóm: ("G1", [optA1, optA2], 0) và ("G2", [optB1], 1); cả 3 đều selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-04` | Phân hoạch | choices: P4; allow_multiple_selected: P3 (False) | 2 lựa chọn cùng nhóm "G1" có giá trị "1", "2"; value=["1", "2"], allow_multiple_selected=False | optgroups("tracks", ["1", "2"]) | 1 nhóm ("G1", [opt1, opt2], 0): opt1.selected is True, opt2.selected is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-05` | Phân hoạch | choices: P4 (group_by trả về None); value: P1 (không khớp) | 1 lựa chọn có .instance nhưng group_by trả về None; value=["99"] | optgroups("tracks", ["99"]) | 1 nhóm (None, [opt], 0) với selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-06` | Biên | len(choices) = 0 (min, vòng lặp 0 lần) | self.choices = [] | optgroups("f", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-07` | Cận biên | len(choices) = 1 (min+1, vòng lặp 1 lần) | 1 lựa chọn thuộc nhóm "G1" | optgroups("f", ["1"]) | Trả về 1 nhóm ("G1", [opt0], 0) với subindex=0, selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-08` | Cận biên | len(choices) = 2 (min+2, 2 lựa chọn khác nhóm) | 2 lựa chọn khác nhóm "G1" và "G2" | optgroups("f", []) | Trả về 2 nhóm với group_index là 0 và 1 | Đúng như kết quả mong đợi | **Pass** |
