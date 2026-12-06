# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-243` (`I18nMarkdownTextarea.format_output`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_243_I18nMarkdownTextarea_format_output.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số widget con (rendered_widgets) | Số lượng phần tử (bước nhảy 1) | 1 widget | 0 widget (min, không thể < 0), 1 widget (biên <= 1), 2 widget (cận biên trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mã định danh thẻ (id_).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số widget con (rendered_widgets) | P1: có 0 hoặc 1 widget (<= 1) → thêm class i18n-form-single-language; P2: có từ 2 widget trở lên → không thêm class i18n-form-single-language | không có |
| Mã định danh thẻ (id_) | P1: chuỗi thường không chứa ký tự HTML đặc biệt; P2: chuỗi có ký tự HTML đặc biệt (<, >, ", &) → được escape(); P3: chuỗi rỗng "" | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-243-BB-01` | Phân hoạch | rendered_widgets: P1; id_: P1 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>"], "id_bio") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_bio"><textarea>en</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-02` | Phân hoạch | rendered_widgets: P2; id_: P1 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>", "<textarea>de</textarea>"], "id_bio") | '<div class="i18n-form-group i18n-markdown-group" id="id_bio"><textarea>en</textarea><textarea>de</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-03` | Phân hoạch | rendered_widgets: P1; id_: P2 | Khởi tạo đối tượng self giả | format_output(["<textarea>en</textarea>"], 'id_"x"<y>&z') | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_&quot;x&quot;&lt;y&gt;&amp;z"><textarea>en</textarea></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-04` | Phân hoạch | rendered_widgets: P1; id_: P3 | Khởi tạo đối tượng self giả | format_output([], "") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id=""></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-05` | Biên | len(rendered_widgets) = 0 (min, không thể < 0, P1) | Khởi tạo đối tượng self giả | format_output([], "id_a") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-06` | Biên | len(rendered_widgets) = 1 (biên <= 1, max P1) | Khởi tạo đối tượng self giả | format_output(["<w1/>"], "id_a") | '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-243-BB-07` | Cận biên | len(rendered_widgets) = 2 (biên + 1, min P2) | Khởi tạo đối tượng self giả | format_output(["<w1/>", "<w2/>"], "id_a") | '<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_243_I18nMarkdownTextarea_format_output.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_243_I18nMarkdownTextarea_format_output.py
"""V2-243 (I18nMarkdownTextarea.format_output) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): rendered_widgets
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): id_
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import I18nMarkdownTextarea

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_v2_243_bb_01_single_widget_plain_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>"], "id_bio"
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_bio"><textarea>en</textarea></div>'
    )

def test_v2_243_bb_02_multiple_widgets_plain_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>", "<textarea>de</textarea>"], "id_bio"
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group" id="id_bio"><textarea>en</textarea><textarea>de</textarea></div>'
    )

def test_v2_243_bb_03_id_html_escaped():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(
        self_stub, ["<textarea>en</textarea>"], 'id_"x"<y>&z'
    )
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_&quot;x&quot;&lt;y&gt;&amp;z"><textarea>en</textarea></div>'
    )

def test_v2_243_bb_04_empty_widgets_empty_id():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, [], "")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id=""></div>'
    )

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_v2_243_bb_05_boundary_zero_widgets():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, [], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>'
    )

def test_v2_243_bb_06_boundary_one_widget():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, ["<w1/>"], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>'
    )

def test_v2_243_bb_07_near_boundary_two_widgets():
    self_stub = SimpleNamespace()
    result = I18nMarkdownTextarea.format_output(self_stub, ["<w1/>", "<w2/>"], "id_a")
    assert (
        result
        == '<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>'
    )
```
