# Kiểm thử Hộp đen hợp nhất — V2-146 (`CssWidget.get_context`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_146_CssWidget_get_context.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Attrs["id"] (trong context["widget"]["attrs"]) | Số nguyên (bước nhảy 1) | giá trị nguyên giữa miền hợp lệ | độ dài id = 0 ("") vs ≥ 1 |
| Subwidgets & self.widgets_names | Độ dài chuỗi (bước nhảy 1 ký tự) | chuỗi hợp lệ giữa miền | số phần tử = 0 (biên dưới), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Attrs["aria-invalid"] (trong context["widget"]["attrs"]).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Attrs["aria-invalid"] (trong context["widget"]["attrs"]) | P1: có mặt → has_error = True; P2: vắng mặt → has_error = False | — |
| Attrs["id"] (trong context["widget"]["attrs"]) | P1: chuỗi không rỗng → gán id = f"{widget_id}{suffix}" cho từng subwidget; P2: vắng mặt (None) hoặc "" → giữ nguyên subwidgets | — |
| Subwidgets & self.widgets_names | P1: cùng độ dài (len(subwidgets) == len(widgets_names)) | P2: khác độ dài khi widget_id truthy → ValueError |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-146-BB-01` | Phân hoạch | aria-invalid: P2 (vắng); id: P1 ("id_css"); subwidgets: P1 (2 phần tử) | CssWidget() với super().get_context trả về 2 subwidget và attrs={"id": "id_css"} | widget.get_context("css", None, {"id": "id_css"}) | has_error is False; subwidgets[0]["attrs"]["id"] == "id_css", subwidgets[1]["attrs"]["id"] == "id_css_text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-02` | Phân hoạch | aria-invalid: P1 (có "true"); id: P1 ("id_css") | attrs={"id": "id_css", "aria-invalid": "true"} | widget.get_context("css", None, attrs) | has_error is True; subwidgets được gán id tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-03` | Phân hoạch | aria-invalid: P2; id: P2 (không có "id") | attrs={}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {}) | has_error is False; subwidget["attrs"]["id"] giữ nguyên "orig" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-04` | Phân hoạch | aria-invalid: P2; id: P2 ("id": "") | attrs={"id": ""}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {"id": ""}) | has_error is False; không ghi đè subwidget["attrs"]["id"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-05` | Phân hoạch | id: P1 ("id_css"); subwidgets: P2 (lệch độ dài) | subwidgets có 1 phần tử; widgets_names có 2 phần tử | widget.get_context("css", None, {"id": "id_css"}) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-06` | Biên | len(subwidgets) = len(widgets_names) = 0 (min, vòng lặp 0 lần) | attrs={"id": "id_css"}, subwidgets=[], widgets_names=[] | widget.get_context("css", None, attrs) | Trả về context với subwidgets == [], không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-07` | Cận biên | len(subwidgets) = len(widgets_names) = 1 (min+1, vòng lặp 1 lần) | attrs={"id": "id_css"}, subwidgets=[{"attrs": {}}], widgets_names=["_0"] | widget.get_context("css", None, attrs) | subwidgets[0]["attrs"]["id"] == "id_css_0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-08` | Cận biên | len(subwidgets) = len(widgets_names) = 2 (min+2, vòng lặp 2 lần) | attrs={"id": "id_css"}, 2 subwidgets, widgets_names=["", "_text"] | widget.get_context("css", None, attrs) | id lần lượt là "id_css" và "id_css_text" | Đúng như kết quả mong đợi | **Pass** |
