# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-196` (`SubmissionInfoForm.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 198–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_196_SubmissionInfoForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-196-WB-01 | `START → 1 → 2 → 1 → 3 → 5 → EXIT` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L206 (Sai) |
| P2 | V2-196-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → 5 → EXIT` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L205 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-196-WB-01 | P1 | `test_submission_info_form_save_empty_loop_and_image_false` | saved = object(); form1 = SubmissionInfoForm.__new__(SubmissionInfoForm); form1.default_values = {} (+6 thiết lập) | assert form1.save(commit=False) is saved; form1.instance.process_image.assert_not_called(); assert form2.save(commit=True) is saved (+2 assert) | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L206 (Sai) | Pass |
| V2-196-WB-02 | P2 | `test_submission_info_form_save_loop_and_image_true` | saved = object(); form = SubmissionInfoForm.__new__(SubmissionInfoForm); form.default_values = {'k1': 'v1', 'k2': 'v2'} (+3 thiết lập) | assert res is saved; assert form.instance.k1 == 'v1'; assert form.instance.k2 == 'v2' (+1 assert) | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L205 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_196_SubmissionInfoForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_196_SubmissionInfoForm_save.py
# V2-196 (SubmissionInfoForm.save) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django import forms

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm

pytestmark = pytest.mark.unit


def test_submission_info_form_save_loop_and_image_true(monkeypatch):
    """Phủ nhánh L199->L200 (lặp 2 lần), L199->L201 (thoát), L204->L205 (Đúng)."""
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)
    form = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form.default_values = {"k1": "v1", "k2": "v2"}
    form.cleaned_data = {"image": "pic.png"}
    form.instance = SimpleNamespace(process_image=MagicMock())

    res = form.save(commit=True)

    assert res is saved
    assert form.instance.k1 == "v1"
    assert form.instance.k2 == "v2"
    form.instance.process_image.assert_called_once_with("image")


def test_submission_info_form_save_empty_loop_and_image_false(monkeypatch):
    """Phủ nhánh L199->L201 (0 lần lặp) và L204->L206 (Sai: commit=False hoặc không có 'image')."""
    saved = object()
    monkeypatch.setattr(forms.ModelForm, "save", lambda self, commit=True, **kw: saved)

    form1 = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form1.default_values = {}
    form1.cleaned_data = {"image": "pic.png"}
    form1.instance = SimpleNamespace(process_image=MagicMock())
    assert form1.save(commit=False) is saved
    form1.instance.process_image.assert_not_called()

    form2 = SubmissionInfoForm.__new__(SubmissionInfoForm)
    form2.default_values = {"k1": "v1"}
    form2.cleaned_data = {}
    form2.instance = SimpleNamespace(process_image=MagicMock())
    assert form2.save(commit=True) is saved
    assert form2.instance.k1 == "v1"
    form2.instance.process_image.assert_not_called()
```
