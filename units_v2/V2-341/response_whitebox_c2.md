# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-341` (`ComposeTeamsMail.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/mails.py` (dòng 600–607)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_341_ComposeTeamsMail_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-341-WB-01 | `START → 1 → 2 → EXIT` | L601→L602 (Đúng) |
| P2 | V2-341-WB-02 | `START → 1 → 3 → EXIT` | L601→L603 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-341-WB-01 | P1 | `test_c2_branch_L601_to_L602_preview_true` | expected = HttpResponse('preview-ok'); super_mock = MagicMock(return_value=expected); view = ComposeTeamsMail() (+3 thiết lập) | assert result is expected; super_mock.assert_called_once_with(form); form.save.assert_not_called() | L601→L602 (Đúng) | Pass |
| V2-341-WB-02 | P2 | `test_c2_branch_L601_to_L603_preview_false` | msg_calls = []; redirect_calls = []; sentinel = object() (+5 thiết lập) | assert result is sentinel; form.save.assert_called_once_with(); assert msg_calls == [(view.request, '3 emails have been sent.')] (+1 assert) | L601→L603 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_341_ComposeTeamsMail_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_341_ComposeTeamsMail_form_valid.py
# V2-341 (ComposeTeamsMail.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import HttpResponse

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView, ComposeTeamsMail

pytestmark = pytest.mark.unit


def test_c2_branch_L601_to_L602_preview_true(monkeypatch):
    """Phủ nhánh L601->L602 (Đúng): action == 'preview' -> super().form_valid(form)."""
    expected = HttpResponse("preview-ok")
    super_mock = MagicMock(return_value=expected)
    monkeypatch.setattr(ComposeMailBaseView, "form_valid", super_mock)

    view = ComposeTeamsMail()
    view.request = SimpleNamespace(POST={"action": "preview"})
    form = MagicMock()

    result = view.form_valid(form)

    assert result is expected
    super_mock.assert_called_once_with(form)
    form.save.assert_not_called()


def test_c2_branch_L601_to_L603_preview_false(monkeypatch):
    """Phủ nhánh L601->L603 (Sai): action != 'preview' -> save, message, redirect."""
    msg_calls = []
    monkeypatch.setattr(
        mails_views.messages, "success", lambda req, text: msg_calls.append((req, str(text)))
    )
    redirect_calls = []
    sentinel = object()
    monkeypatch.setattr(
        mails_views, "redirect", lambda url: (redirect_calls.append(url), sentinel)[1]
    )

    view = ComposeTeamsMail()
    view.request = SimpleNamespace(POST={"action": "send"})
    view.get_success_url = lambda: "/orga/mails/outbox/"
    form = SimpleNamespace(save=MagicMock(return_value=[object(), object(), object()]))

    result = view.form_valid(form)

    assert result is sentinel
    form.save.assert_called_once_with()
    assert msg_calls == [(view.request, "3 emails have been sent.")]
    assert redirect_calls == ["/orga/mails/outbox/"]
```
