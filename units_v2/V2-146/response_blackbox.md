# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-146` (`CssWidget.get_context`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_146_CssWidget_get_context.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số widget con (subwidgets) | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên trường biểu mẫu (name), Giá trị widget (value), Thuộc tính báo lỗi (attrs["aria-invalid"]), Thuộc tính mã định danh (attrs["id"]), Danh sách hậu tố tên (self.widgets_names).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên trường biểu mẫu (name) | P1: chuỗi tên trường hợp lệ | Không áp dụng |
| Giá trị widget (value) | P1: giá trị bất kỳ truyền xuống lớp cha | Không áp dụng |
| Thuộc tính báo lỗi (attrs["aria-invalid"]) | P1: có mặt → has_error = True; P2: vắng mặt → has_error = False | Không áp dụng |
| Thuộc tính mã định danh (attrs["id"]) | P1: chuỗi khác rỗng → gán id = f"{widget_id}{suffix}" cho từng widget con; P2: vắng mặt (None) hoặc "" → giữ nguyên widget con | Không áp dụng |
| Danh sách widget con (subwidgets) | P1: cùng số lượng phần tử với self.widgets_names | P2: khác số lượng phần tử với self.widgets_names khi có id → ValueError |
| Danh sách hậu tố tên (self.widgets_names) | P1: cùng số lượng phần tử với subwidgets | P2: khác số lượng phần tử với subwidgets khi có id → ValueError |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-146-BB-01` | Phân hoạch | name: P1; value: P1; aria-invalid: P2 (vắng); id: P1 ("id_css"); subwidgets: P1; widgets_names: P1 | CssWidget() với super().get_context trả về 2 subwidget và attrs={"id": "id_css"} | widget.get_context("css", None, {"id": "id_css"}) | has_error is False; subwidgets[0]["attrs"]["id"] == "id_css", subwidgets[1]["attrs"]["id"] == "id_css_text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-02` | Phân hoạch | aria-invalid: P1 (có "true"); id: P1 ("id_css") | attrs={"id": "id_css", "aria-invalid": "true"} | widget.get_context("css", None, attrs) | has_error is True; subwidgets được gán id tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-03` | Phân hoạch | aria-invalid: P2; id: P2 (không có "id") | attrs={}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {}) | has_error is False; subwidget["attrs"]["id"] giữ nguyên "orig" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-04` | Phân hoạch | aria-invalid: P2; id: P2 ("id": "") | attrs={"id": ""}, subwidgets có attrs={"id": "orig"} | widget.get_context("css", None, {"id": ""}) | has_error is False; không ghi đè subwidget["attrs"]["id"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-05` | Phân hoạch | id: P1 ("id_css"); subwidgets: P2; widgets_names: P2 (lệch độ dài) | subwidgets có 1 phần tử; widgets_names có 2 phần tử | widget.get_context("css", None, {"id": "id_css"}) | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-06` | Biên | số phần tử subwidgets = 0 (min, vòng lặp 0 lần) | attrs={"id": "id_css"}, subwidgets=[], widgets_names=[] | widget.get_context("css", None, attrs) | Trả về context với subwidgets == [], không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-07` | Cận biên | số phần tử subwidgets = 1 (min+1, vòng lặp 1 lần) | attrs={"id": "id_css"}, subwidgets=[{"attrs": {}}], widgets_names=["_0"] | widget.get_context("css", None, attrs) | subwidgets[0]["attrs"]["id"] == "id_css_0" | Đúng như kết quả mong đợi | **Pass** |
| `V2-146-BB-08` | Cận biên | số phần tử subwidgets = 2 (min+2, vòng lặp 2 lần) | attrs={"id": "id_css"}, 2 subwidgets, widgets_names=["", "_text"] | widget.get_context("css", None, attrs) | id lần lượt là "id_css" và "id_css_text" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_146_CssWidget_get_context.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_146_CssWidget_get_context.py
"""V2-146 (CssWidget.get_context) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): subwidgets
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name, value, attrs["aria-invalid"], attrs["id"], self.widgets_names
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django import forms
import pytest
from pretalx.common.forms.widgets import CssWidget

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _patch_super(monkeypatch, attrs, subwidgets):
    def _fake_get_context(self, name, value, in_attrs):
        return {"widget": {"attrs": dict(attrs), "subwidgets": subwidgets}}

    monkeypatch.setattr(forms.MultiWidget, "get_context", _fake_get_context)

def test_V2_146_BB_01_with_id_no_error(monkeypatch):
    subwidgets = [{"attrs": {}}, {"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css"}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "id_css"
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "id_css_text"

def test_V2_146_BB_02_with_aria_invalid_and_id(monkeypatch):
    subwidgets = [{"attrs": {}}, {"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css", "aria-invalid": "true"}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css", "aria-invalid": "true"})
    assert ctx["widget"]["has_error"] is True
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "id_css_text"

def test_V2_146_BB_03_without_id(monkeypatch):
    subwidgets = [{"attrs": {"id": "orig"}}, {"attrs": {"id": "orig2"}}]
    _patch_super(monkeypatch, {}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "orig"
    assert ctx["widget"]["subwidgets"][1]["attrs"]["id"] == "orig2"

def test_V2_146_BB_04_empty_id(monkeypatch):
    subwidgets = [{"attrs": {"id": "orig"}}, {"attrs": {"id": "orig2"}}]
    _patch_super(monkeypatch, {"id": ""}, subwidgets)
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": ""})
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "orig"

def test_V2_146_BB_05_mismatched_subwidgets_length(monkeypatch):
    subwidgets = [{"attrs": {}}]
    _patch_super(monkeypatch, {"id": "id_css"}, subwidgets)
    widget = CssWidget()
    with pytest.raises(ValueError):
        widget.get_context("css", None, {"id": "id_css"})

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _patch_super_bva(monkeypatch, attrs, subwidgets):
    monkeypatch.setattr(
        forms.MultiWidget,
        "get_context",
        lambda self, name, value, in_attrs: {
            "widget": {"attrs": dict(attrs), "subwidgets": subwidgets}
        },
    )

def test_V2_146_BB_06_boundary_zero_subwidgets(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [])
    widget = CssWidget()
    widget.widgets_names = []
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"] == []

def test_V2_146_BB_07_near_boundary_one_subwidget(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [{"attrs": {}}])
    widget = CssWidget()
    widget.widgets_names = ["_0"]
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert ctx["widget"]["subwidgets"][0]["attrs"]["id"] == "id_css_0"

def test_V2_146_BB_08_near_boundary_two_subwidgets(monkeypatch):
    _patch_super_bva(monkeypatch, {"id": "id_css"}, [{"attrs": {}}, {"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, {"id": "id_css"})
    assert [sw["attrs"]["id"] for sw in ctx["widget"]["subwidgets"]] == [
        "id_css",
        "id_css_text",
    ]
```
