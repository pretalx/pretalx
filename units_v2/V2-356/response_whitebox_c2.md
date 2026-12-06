# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-356` (`SubmissionSignup.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 969–975)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_356_SubmissionSignup_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-356-WB-01 | `START → 1 → 2 → EXIT` | L971→L972 (Đúng) |
| P2 | V2-356-WB-02 | `START → 1 → 3 → EXIT` | L971→L975 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-356-WB-01 | P1 | `test_V2_356_c2_form_valid` | msg_mock = MagicMock(); redirect_mock = MagicMock(return_value='redirected'); form = MagicMock() (+4 thiết lập) | assert result == 'redirected'; form.save.assert_called_once_with(); msg_mock.assert_called_once_with(req, phrases.base.saved) (+2 assert) | L971→L972 (Đúng) | Pass |
| V2-356-WB-02 | P2 | `test_V2_356_c2_form_invalid` | msg_mock = MagicMock(); form = MagicMock(); form.is_valid.return_value = False (+3 thiết lập) | assert result == 'get_response'; form.save.assert_not_called(); msg_mock.assert_not_called() (+1 assert) | L971→L975 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_356_SubmissionSignup_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_356_SubmissionSignup_post.py
# V2-356 (SubmissionSignup.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionSignup


pytestmark = pytest.mark.unit


def test_V2_356_c2_form_valid(monkeypatch):
    """Phủ nhánh L971->L972 (Đúng): form.is_valid() == True."""
    msg_mock = MagicMock()
    redirect_mock = MagicMock(return_value="redirected")
    monkeypatch.setattr(submission_views.messages, "success", msg_mock)
    monkeypatch.setattr(submission_views, "redirect", redirect_mock)

    form = MagicMock()
    form.is_valid.return_value = True
    req = SimpleNamespace()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(orga_urls=SimpleNamespace(signup="/signup/")),
        get=MagicMock(),
    )

    result = SubmissionSignup.post(view, req)

    assert result == "redirected"
    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(req, phrases.base.saved)
    redirect_mock.assert_called_once_with("/signup/")
    view.get.assert_not_called()


def test_V2_356_c2_form_invalid(monkeypatch):
    """Phủ nhánh L971->L975 (Sai): form.is_valid() == False."""
    msg_mock = MagicMock()
    monkeypatch.setattr(submission_views.messages, "success", msg_mock)

    form = MagicMock()
    form.is_valid.return_value = False
    req = SimpleNamespace()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(orga_urls=SimpleNamespace(signup="/signup/")),
        get=MagicMock(return_value="get_response"),
    )

    result = SubmissionSignup.post(view, req, 1, x=2)

    assert result == "get_response"
    form.save.assert_not_called()
    msg_mock.assert_not_called()
    view.get.assert_called_once_with(req, 1, x=2)
```
