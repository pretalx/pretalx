# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-392` (`Submission.integer_uuid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/submission.py` (dòng 508–529)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_392_Submission_integer_uuid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-392-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L526→L527 (lặp); L526→L529 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-392-WB-01 | P1 | `test_submission_integer_uuid_encodes_code_and_empty` | empty_sub = SimpleNamespace(code_charset=Submission.code_charset, code=''); sample_code = Submission.code_charset[0] + '0'; coded_sub = SimpleNamespace(code_charset=Submission.code_charset, code=sample_code) (+1 thiết l… | assert Submission.integer_uuid.func(empty_sub) == 0; assert Submission.integer_uuid.func(coded_sub) == base - 1 | L526→L527 (lặp); L526→L529 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_392_Submission_integer_uuid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_392_Submission_integer_uuid.py
# U309 (Submission.integer_uuid) — Bộ test Hộp trắng (C2)
from datetime import timedelta
from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from django.utils.timezone import now
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.models.submission import Submission


pytestmark = pytest.mark.unit

def _make_submission_for_editable(
    *,
    has_event=True,
    state=SubmissionStates.DRAFT,
    type_deadline=None,
    cfp_deadline=None,
    access_code=None,
    track_requires_code=False,
    has_track=True,
    type_requires_code=False,
    speakers_can_edit=True,
    active_review_phase=None,
):
    if not has_event:
        class _NoEvent:
            @property
            def event(self):
                raise ObjectDoesNotExist

        return _NoEvent()

    event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=cfp_deadline),
        get_feature_flag=lambda name: speakers_can_edit
        if name == "speakers_can_edit_submissions"
        else False,
        active_review_phase=active_review_phase,
    )
    track = (
        SimpleNamespace(requires_access_code=track_requires_code) if has_track else None
    )
    submission_type = SimpleNamespace(
        deadline=type_deadline,
        requires_access_code=type_requires_code,
    )
    return SimpleNamespace(
        event=event,
        state=state,
        submission_type=submission_type,
        track=track,
        access_code=access_code,
    )


def test_submission_integer_uuid_encodes_code_and_empty():
    empty_sub = SimpleNamespace(code_charset=Submission.code_charset, code="")
    sample_code = Submission.code_charset[0] + "0"
    coded_sub = SimpleNamespace(code_charset=Submission.code_charset, code=sample_code)
    base = len(Submission.code_charset) + 6

    assert Submission.integer_uuid.func(empty_sub) == 0
    assert Submission.integer_uuid.func(coded_sub) == base - 1
```
