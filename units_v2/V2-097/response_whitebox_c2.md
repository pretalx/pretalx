# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-097` (`AccessCodeSendForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 58–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_097_AccessCodeSendForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-097-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 9 → EXIT` | L70→L78 (Sai); L79→L87 (Sai); L87→L88 (Đúng); L91→L100 (Sai) |
| P2 | V2-097-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 7 → 8 → 9 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 7 → 9 → EXIT` | L70→L71 (Đúng); L79→L80 (Đúng); L87→L91 (Sai); L91→L92 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-097-WB-01 | P1 | `test_c2_L70_false_L79_false_L87_true_L91_false` | AccessCodeSendForm(instance=_make_inst(), user=SimpleNamespace(name='Admin')); text = form_stubs['kwargs']['initial']['text'] | assert 'It will allow you to submit a proposal to our CfP.' in text; assert 'valid until' not in text | L70→L78 (Sai); L79→L87 (Sai); L87→L88 (Đúng); L91→L100 (Sai) | Pass |
| V2-097-WB-02 | P2 | `test_c2_L70_true_L79_true_L87_false_L91_true` | AccessCodeSendForm(instance=_make_inst(tracks=['Core'], types=['Keynote'], valid_until=da…; text = form_stubs['kwargs']['initial']['text'] | assert 'track(s): Core.' in text; assert 'session type(s): Keynote.' in text; assert 'This access code is valid until 2026-08-01 09:00.' in text (+1 assert) | L70→L71 (Đúng); L79→L80 (Đúng); L87→L91 (Sai); L91→L92 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_097_AccessCodeSendForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_097_AccessCodeSendForm___init.py
# V2-097 (AccessCodeSendForm.__init__) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.submission.interfaces.forms import access_code as ac_module
from pretalx.submission.interfaces.forms.access_code import AccessCodeSendForm

pytestmark = pytest.mark.unit


@pytest.fixture
def form_stubs(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["kwargs"] = kwargs

    monkeypatch.setattr(forms.Form, "__init__", fake_super_init)
    monkeypatch.setattr(
        ac_module,
        "get_mail_context",
        lambda event, inviting_user, safe_extra_context: {
            "url": safe_extra_context["url"],
            "inviting_speaker": inviting_user.name,
        },
    )
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: s)
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured


def _make_inst(*, tracks=(), types=(), valid_until=None):
    return SimpleNamespace(
        event=SimpleNamespace(name="EventX"),
        tracks=SimpleNamespace(all=lambda: [SimpleNamespace(name=t) for t in tracks]),
        submission_types=SimpleNamespace(all=lambda: [SimpleNamespace(name=s) for s in types]),
        valid_until=valid_until,
        urls=SimpleNamespace(cfp_url="https://example.com/x"),
    )


def test_c2_L70_false_L79_false_L87_true_L91_false(form_stubs):
    """Phủ nhánh L70->L78 (Sai), L79->L87 (Sai), L87->L88 (Đúng), L91->L100 (Sai)."""
    AccessCodeSendForm(instance=_make_inst(), user=SimpleNamespace(name="Admin"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "It will allow you to submit a proposal to our CfP." in text
    assert "valid until" not in text


def test_c2_L70_true_L79_true_L87_false_L91_true(form_stubs):
    """Phủ nhánh L70->L71 (Đúng), L79->L80 (Đúng), L87->L91 (Sai), L91->L92 (Đúng)."""
    AccessCodeSendForm(
        instance=_make_inst(
            tracks=["Core"],
            types=["Keynote"],
            valid_until=datetime(2026, 8, 1, 9, 0, 0),
        ),
        user=SimpleNamespace(name="Admin"),
    )
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): Core." in text
    assert "session type(s): Keynote." in text
    assert "This access code is valid until 2026-08-01 09:00." in text
    assert "It will allow you to submit a proposal to our CfP." not in text
```
