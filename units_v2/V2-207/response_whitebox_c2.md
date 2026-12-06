# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-207` (`FeedbackView.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 296–302)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_207_FeedbackView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-207-WB-01 | `START → 1 → 2 → EXIT` | L297→L298 (Đúng) |
| P2 | V2-207-WB-02 | `START → 1 → 3 → EXIT` | L297→L299 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-207-WB-01 | P1 | `test_feedback_view_form_valid_cannot_give_feedback` | invalid_resp = object(); msg_mock = MagicMock(); view = FeedbackView.__new__(FeedbackView) (+3 thiết lập) | assert view.form_valid(form) is invalid_resp; form.save.assert_not_called(); msg_mock.assert_not_called() | L297→L298 (Đúng) | Pass |
| V2-207-WB-02 | P2 | `test_feedback_view_form_valid_allowed` | valid_resp = object(); msg_mock = MagicMock(); view = FeedbackView.__new__(FeedbackView) (+3 thiết lập) | assert view.form_valid(form) is valid_resp; form.save.assert_called_once_with(); msg_mock.assert_called_once_with(view.request, 'FEEDBACK_OK') | L297→L299 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_207_FeedbackView_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_207_FeedbackView_form_valid.py
# V2-207 (FeedbackView.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.views.generic import FormView

from pretalx.agenda.views import talk as talk_views
from pretalx.agenda.views.talk import FeedbackView

pytestmark = pytest.mark.unit


def test_feedback_view_form_valid_cannot_give_feedback(monkeypatch):
    """Phủ nhánh L297->L298 (Đúng: not self.can_give_feedback)."""
    invalid_resp = object()
    monkeypatch.setattr(FormView, "form_invalid", lambda self, form: invalid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)

    view = FeedbackView.__new__(FeedbackView)
    view.__dict__["can_give_feedback"] = False
    view.request = SimpleNamespace()
    form = MagicMock()

    assert view.form_valid(form) is invalid_resp
    form.save.assert_not_called()
    msg_mock.assert_not_called()


def test_feedback_view_form_valid_allowed(monkeypatch):
    """Phủ nhánh L297->L299 (Sai: self.can_give_feedback là True)."""
    valid_resp = object()
    monkeypatch.setattr(FormView, "form_valid", lambda self, form: valid_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(talk_views.messages, "success", msg_mock)
    monkeypatch.setattr(
        talk_views,
        "phrases",
        SimpleNamespace(agenda=SimpleNamespace(feedback_success="FEEDBACK_OK")),
    )

    view = FeedbackView.__new__(FeedbackView)
    view.__dict__["can_give_feedback"] = True
    view.request = SimpleNamespace()
    form = MagicMock()

    assert view.form_valid(form) is valid_resp
    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "FEEDBACK_OK")
```
