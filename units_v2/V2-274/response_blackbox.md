# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-274` (`CRUDView.get_form_kwargs`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_274_CRUDView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event | P1: có event khác None (có event.locales); P2: None hoặc không có thuộc tính event | không có |
| Self.form_class | P1: lớp con của PretalxI18nModelForm; P2: lớp khác không kế thừa PretalxI18nModelForm | P3: không phải type (khi event khác None) → TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-274-BB-01` | Phân hoạch | event: P1; form_class: P1 | event = SimpleNamespace(locales=["en", "de"]), SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {"locales": ["en", "de"], "event": event} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-02` | Phân hoạch | event: P2; form_class: P1 | request không có event, SubForm(PretalxI18nModelForm) | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-03` | Phân hoạch | event: P1; form_class: P2 | event khác None, PlainForm không kế thừa PretalxI18nModelForm | CRUDView.get_form_kwargs(self_gia) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-274-BB-04` | Phân hoạch | event: P1; form_class: P3 | event khác None, form_class = None | CRUDView.get_form_kwargs(self_gia) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_274_CRUDView_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_274_CRUDView_get_form_kwargs.py
"""V2-274 (CRUDView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event, self.form_class
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.forms.mixins import PretalxI18nModelForm

from pretalx.common.views.generic import CRUDView

class _DummyI18nForm(PretalxI18nModelForm):
    pass

class _DummyPlainForm:
    pass

def test_V2_274_BB_01_event_and_i18n_form():
    event = SimpleNamespace(locales=["en", "de"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_DummyI18nForm,
    )
    assert CRUDView.get_form_kwargs(view) == {
        "locales": ["en", "de"],
        "event": event,
    }

def test_V2_274_BB_02_no_event_returns_empty():
    view = SimpleNamespace(
        request=SimpleNamespace(),
        form_class=_DummyI18nForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}

def test_V2_274_BB_03_non_i18n_form_returns_empty():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=_DummyPlainForm,
    )
    assert CRUDView.get_form_kwargs(view) == {}

def test_V2_274_BB_04_invalid_form_class_raises_type_error():
    event = SimpleNamespace(locales=["en"])
    view = SimpleNamespace(
        request=SimpleNamespace(event=event),
        form_class=None,
    )
    with pytest.raises(TypeError):
        CRUDView.get_form_kwargs(view)
```
