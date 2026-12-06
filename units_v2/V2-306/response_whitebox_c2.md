# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-306` (`WriteSessionMailForm.speaker_only_recipients`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-306-WB-01 | `START → 1 → 2 → EXIT` | L144→L145 (Đúng) |
| P2 | V2-306-WB-02 | `START → 1 → 2 → EXIT` | L144→L145 (Đúng) |
| P3 | V2-306-WB-03 | `START → 1 → 3 → EXIT` | L144→L146 (Sai) |
| P4 | V2-306-WB-04 | `START → 1 → 3 → EXIT` | L144→L146 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-306-WB-01 | P1 | `test_V2_306_C2_branch_L144_true_no_cleaned_data` | obj = SimpleNamespace(cleaned_data=None, has_filters=False) | assert _eval_prop(obj) is False | L144→L145 (Đúng) | Pass |
| V2-306-WB-02 | P2 | `test_V2_306_C2_branch_L144_true_no_speakers` | obj = SimpleNamespace(cleaned_data={'speakers': []}, has_filters=False) | assert _eval_prop(obj) is False | L144→L145 (Đúng) | Pass |
| V2-306-WB-03 | P3 | `test_V2_306_C2_branch_L144_false_returns_true` | obj = SimpleNamespace(cleaned_data={'speakers': ['s1'], 'submissions': []}, has_filters=F… | assert _eval_prop(obj) is True | L144→L146 (Sai) | Pass |
| V2-306-WB-04 | P4 | `test_V2_306_C2_branch_L144_false_returns_false_with_filters` | obj = SimpleNamespace(cleaned_data={'speakers': ['s1'], 'submissions': []}, has_filters=T… | assert _eval_prop(obj) is False | L144→L146 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py
# V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm

pytestmark = pytest.mark.unit


def _eval_prop(obj):
    return WriteSessionMailForm.speaker_only_recipients.fget(obj)


def test_V2_306_C2_branch_L144_true_no_cleaned_data():
    """Phủ nhánh L144->L145 (Đúng): cleaned_data là None."""
    obj = SimpleNamespace(cleaned_data=None, has_filters=False)
    assert _eval_prop(obj) is False


def test_V2_306_C2_branch_L144_true_no_speakers():
    """Phủ nhánh L144->L145 (Đúng): cleaned_data có nhưng speakers rỗng."""
    obj = SimpleNamespace(cleaned_data={"speakers": []}, has_filters=False)
    assert _eval_prop(obj) is False


def test_V2_306_C2_branch_L144_false_returns_true():
    """Phủ nhánh L144->L146 (Sai): chỉ có speakers, không có submissions/filters."""
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True


def test_V2_306_C2_branch_L144_false_returns_false_with_filters():
    """Phủ nhánh L144->L146 (Sai): có speakers nhưng has_filters=True."""
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=True,
    )
    assert _eval_prop(obj) is False
```
