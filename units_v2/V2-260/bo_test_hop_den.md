# Kiểm thử Hộp đen hợp nhất — V2-260 (`MultiChoiceFilter.get_widget`)

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_260_MultiChoiceFilter_get_widget.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn (self.choices) | Số lượng phần tử (bước nhảy 1) | 1 lựa chọn | 0 lựa chọn (min, không thể < 0), 1 lựa chọn (cận biên dưới), 2 lựa chọn (nhiều lựa chọn) |
| Số đếm của lựa chọn (choice.count) | Số nguyên (bước nhảy 1) | 5 | 0 (min, không thể < 0 khi đếm, dùng choice.count or 0), 1 (cận biên dưới > 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hiển thị bộ đếm (self.with_counts), Nhãn tiêu đề (self.label), Trường màu sắc (self._colors()).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hiển thị bộ đếm (self.with_counts) | P1: True → dùng SelectMultipleWithCount kèm CountableOption; P2: False → dùng EnhancedSelectMultiple | không có |
| Nhãn tiêu đề (self.label) | P1: chuỗi không rỗng → gán vào attrs["title"]; P2: None hoặc chuỗi rỗng "" → attrs["title"] = "" | không có |
| Danh sách lựa chọn (self.choices) | P1: danh sách rỗng [] → widget.choices rỗng; P2: có từ 1 lựa chọn trở lên → chuyển đổi từng lựa chọn | không có |
| Số đếm của lựa chọn (choice.count) | P1: số nguyên dương (>= 1) → giữ nguyên giá trị đếm; P2: 0 hoặc None → quy về 0 khi with_counts=True | không có |
| Trường màu sắc (self._colors()) | P1: có tên trường màu (vd "color"); P2: None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-260-BB-01` | Phân hoạch | with_counts: P1; label: P1; choices: P2; count: P1; _colors: P1 | self._colors() -> "color" | with_counts=True, label="Track", choices=[FilterChoice("t1", "Main", count=5)] | Trả về SelectMultipleWithCount, attrs={"title": "Track", "data-deferred": "true"}, widget.choices == [("t1", CountableOption("Main", 5))] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-02` | Phân hoạch | with_counts: P1; label: P2; choices: P2; count: P2 (None); _colors: P2 | self._colors() -> None | with_counts=True, label=None, choices=[FilterChoice("t2", "Other", count=None)] | Trả về SelectMultipleWithCount, attrs["title"] == "", widget.choices[0][1].count == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-03` | Phân hoạch | with_counts: P2; label: P1; choices: P2; _colors: P2 | self._colors() -> None | with_counts=False, label="State", choices=[FilterChoice("acc", "Accepted", count=3)] | Trả về EnhancedSelectMultiple, attrs={"title": "State", "data-deferred": "true"}, widget.choices == [("acc", "Accepted")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-04` | Phân hoạch | with_counts: P2; label: P2; choices: P1; _colors: P2 | self._colors() -> None | with_counts=False, label="", choices=[] | Trả về EnhancedSelectMultiple, attrs["title"] == "", widget.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-05` | Biên | len(self.choices) = 0 (min, không thể < 0) | self._colors() -> None | with_counts=True, label="Tags", choices=[] | Trả về SelectMultipleWithCount, widget.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-06` | Biên | len(self.choices) = 1; choice.count = 0 (min, không thể < 0) | self._colors() -> None | with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=0)] | len(widget.choices) == 1, widget.choices[0][1].count == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-07` | Cận biên | len(self.choices) = 1; choice.count = 1 (cận biên dưới) | self._colors() -> None | with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=1)] | len(widget.choices) == 1, widget.choices[0][1].count == 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-260-BB-08` | Cận biên | len(self.choices) = 2 (nhiều lựa chọn) | self._colors() -> None | with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=5), FilterChoice("b", "Beta", count=5)] | len(widget.choices) == 2, cả hai lựa chọn đều có count == 5 | Đúng như kết quả mong đợi | **Pass** |
