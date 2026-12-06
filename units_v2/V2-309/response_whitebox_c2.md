# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-309` (`RemoveSpeakerForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 45–48)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_309_RemoveSpeakerForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-309-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → EXIT` | L47→L48 (Đúng); L47→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-309-WB-01 | P1 | `test_remove_speaker_form_init_keeps_or_pops_delete_profile` | form_without_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=False); form_with_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=True) | assert 'delete_profile' not in form_without_delete.fields; assert 'delete_profile' in form_with_delete.fields | L47→L48 (Đúng); L47→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_309_RemoveSpeakerForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_309_RemoveSpeakerForm___init.py
# U358 (RemoveSpeakerForm.__init__) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import submission as submission_forms
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit

def _make_event(*, named_locales=None, locale="en"):
    return SimpleNamespace(
        orga_urls=SimpleNamespace(speaker_search="/orga/speakers/search"),
        named_locales=named_locales if named_locales is not None else [("en", "English")],
        locale=locale,
    )


def test_remove_speaker_form_init_keeps_or_pops_delete_profile():
    form_without_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=False)
    form_with_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=True)

    assert "delete_profile" not in form_without_delete.fields
    assert "delete_profile" in form_with_delete.fields
```
