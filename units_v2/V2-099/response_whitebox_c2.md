# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-099` (`has_reviewer_access`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/rules.py` (dòng 156–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_099_has_reviewer_access.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-099-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L174 (Sai) |
| P2 | V2-099-WB-02 | `START → 1 → 3 → 5 → 7 → 11 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L175 (Sai) |
| P3 | V2-099-WB-03 | `START → 1 → 2 → EXIT` | L157→L158 (Đúng) |
| P4 | V2-099-WB-04 | `START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → 6 → EXIT` | L157→L159 (Sai); L164→L169 (Đúng) |
| P5 | V2-099-WB-05 | `START → 1 → 3 → 5 → 6 → EXIT` | L157→L159 (Sai); L164→L169 (Đúng) |
| P6 | V2-099-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L173 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-099-WB-01 | P1 | `test_c2_L170_true_L172_false_track_filter` | Gọi `test_c2_L170_true_L172_false_track_filter` | assert has_reviewer_access(_user(tracks=[1]), _sub(visibility='all', track_id=1)) is True; assert has_reviewer_access(_user(tracks=[2]), _sub(visibility='all', track_id=1)) is False | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L174 (Sai) | Pass |
| V2-099-WB-02 | P2 | `test_c2_L170_false_assigned_reviewers` | u = _user() | assert has_reviewer_access(u, _sub(visibility='assigned', assigned=[u])) is True; assert has_reviewer_access(u, _sub(visibility='assigned', assigned=[])) is False | L157→L159 (Sai); L164→L170 (Sai); L170→L175 (Sai) | Pass |
| V2-099-WB-03 | P3 | `test_c2_L157_true_none_and_anonymous` | sub = _sub() | assert has_reviewer_access(None, sub) is False; assert has_reviewer_access(_user(anon=True), sub) is False | L157→L158 (Đúng) | Pass |
| V2-099-WB-04 | P4 | `test_c2_L162_except_attribute_error_and_object_does_not_exist` | user = _user() | assert has_reviewer_access(user, RaiseAttr()) is False; assert has_reviewer_access(user, RaiseDNE()) is False | L157→L159 (Sai); L164→L169 (Đúng) | Pass |
| V2-099-WB-05 | P5 | `test_c2_L164_true_no_event_no_phase_no_perm` | Gọi `test_c2_L164_true_no_event_no_phase_no_perm` | assert has_reviewer_access(_user(), SimpleNamespace(event=None)) is False; assert has_reviewer_access(_user(), _sub(visibility=None)) is False; assert has_reviewer_access(_user(perms=()), _sub(visibility='all')) is False | L157→L159 (Sai); L164→L169 (Đúng) | Pass |
| V2-099-WB-06 | P6 | `test_c2_L170_true_L172_true_all_tracks_none` | Gọi `test_c2_L170_true_L172_true_all_tracks_none` | assert has_reviewer_access(_user(tracks=None), _sub(visibility='all')) is True | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L173 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_099_has_reviewer_access.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_099_has_reviewer_access.py
# V2-099 (has_reviewer_access) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ObjectDoesNotExist

from pretalx.submission.rules import has_reviewer_access

pytestmark = pytest.mark.unit


def _user(*, anon=False, perms=("is_reviewer",), tracks=None):
    return SimpleNamespace(
        is_anonymous=anon,
        get_permissions_for_event=MagicMock(return_value=set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )


def _sub(*, visibility="all", track_id=1, assigned=()):
    phase = None if visibility is None else SimpleNamespace(proposal_visibility=visibility)
    return SimpleNamespace(
        event=SimpleNamespace(active_review_phase=phase),
        track_id=track_id,
        assigned_reviewers=SimpleNamespace(all=lambda: list(assigned)),
    )


def test_c2_L157_true_none_and_anonymous():
    """Phủ nhánh L157->L158 (Đúng)."""
    sub = _sub()
    assert has_reviewer_access(None, sub) is False
    assert has_reviewer_access(_user(anon=True), sub) is False


def test_c2_L162_except_attribute_error_and_object_does_not_exist():
    """Phủ nhánh except (AttributeError, ObjectDoesNotExist) tại L162->L163."""
    user = _user()

    class RaiseAttr:
        def __getattr__(self, name):
            if name == "event":
                raise AttributeError("broken event")
            raise AttributeError(name)

    class RaiseDNE:
        @property
        def event(self):
            raise ObjectDoesNotExist()

    assert has_reviewer_access(user, RaiseAttr()) is False
    assert has_reviewer_access(user, RaiseDNE()) is False


def test_c2_L164_true_no_event_no_phase_no_perm():
    """Phủ nhánh L157->L159 (Sai) và L164->L169 (Đúng)."""
    assert has_reviewer_access(_user(), SimpleNamespace(event=None)) is False
    assert has_reviewer_access(_user(), _sub(visibility=None)) is False
    assert has_reviewer_access(_user(perms=()), _sub(visibility="all")) is False


def test_c2_L170_true_L172_true_all_tracks_none():
    """Phủ nhánh L164->L170 (Sai), L170->L171 (Đúng), L172->L173 (Đúng)."""
    assert has_reviewer_access(_user(tracks=None), _sub(visibility="all")) is True


def test_c2_L170_true_L172_false_track_filter():
    """Phủ nhánh L170->L171 (Đúng), L172->L174 (Sai) cả khớp và không khớp."""
    assert has_reviewer_access(_user(tracks=[1]), _sub(visibility="all", track_id=1)) is True
    assert has_reviewer_access(_user(tracks=[2]), _sub(visibility="all", track_id=1)) is False


def test_c2_L170_false_assigned_reviewers():
    """Phủ nhánh L170->L175 (Sai) cả True và False."""
    u = _user()
    assert has_reviewer_access(u, _sub(visibility="assigned", assigned=[u])) is True
    assert has_reviewer_access(u, _sub(visibility="assigned", assigned=[])) is False
```
