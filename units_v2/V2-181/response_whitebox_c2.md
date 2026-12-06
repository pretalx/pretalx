# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-181` (`ReviewViewMixin.read_only`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 522–531)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_181_ReviewViewMixin_read_only.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-181-WB-01 | `START → 1 → 3 → 5 → EXIT` | L523→L525 (Sai); L525→L529 (Sai) |
| P2 | V2-181-WB-02 | `START → 1 → 3 → 5 → EXIT` | L523→L525 (Sai); L525→L529 (Sai) |
| P3 | V2-181-WB-03 | `START → 1 → 2 → EXIT` | L523→L524 (Đúng) |
| P4 | V2-181-WB-04 | `START → 1 → 3 → 4 → EXIT` | L523→L525 (Sai); L525→L526 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-181-WB-01 | P1 | `test_V2_181_C2_03_object_none_false_branch` | view, user, submission = _make_view(is_speaker=False, obj=None, get_obj_val=None, has_per… | assert view.read_only is True; user.has_perm.assert_called_once_with('submission.review_submission', submission) | L523→L525 (Sai); L525→L529 (Sai) | Pass |
| V2-181-WB-02 | P2 | `test_V2_181_C2_04_object_adding_false_branch` | review = SimpleNamespace(_state=SimpleNamespace(adding=True)); view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val… | assert view.read_only is False; user.has_perm.assert_called_once_with('submission.review_submission', review) | L523→L525 (Sai); L525→L529 (Sai) | Pass |
| V2-181-WB-03 | P3 | `test_V2_181_C2_01_speaker_true_branch` | view, user, _ = _make_view(is_speaker=True, obj=None, get_obj_val=None, has_perm_val=True) | assert view.read_only is True; user.has_perm.assert_not_called() | L523→L524 (Đúng) | Pass |
| V2-181-WB-04 | P4 | `test_V2_181_C2_02_existing_object_true_branch` | review = SimpleNamespace(_state=SimpleNamespace(adding=False)); view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val… | assert view.read_only is False; user.has_perm.assert_called_once_with('submission.update_review', review) | L523→L525 (Sai); L525→L526 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_181_ReviewViewMixin_read_only.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_181_ReviewViewMixin_read_only.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views.review import ReviewViewMixin


class DummyReviewView(ReviewViewMixin):
    pass


def _make_view(*, is_speaker, obj, get_obj_val, has_perm_val):
    view = DummyReviewView()
    speakers_qs = MagicMock()
    speakers_qs.exists.return_value = is_speaker
    speakers_mgr = MagicMock()
    speakers_mgr.filter.return_value = speakers_qs
    submission = SimpleNamespace(speakers=speakers_mgr)
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm_val))

    view.submission = submission
    view.request = SimpleNamespace(user=user)
    view.object = obj
    view.get_object = MagicMock(return_value=get_obj_val)
    return view, user, submission


def test_V2_181_C2_01_speaker_true_branch():
    """Phủ nhánh L523→L524 (True)."""
    view, user, _ = _make_view(is_speaker=True, obj=None, get_obj_val=None, has_perm_val=True)

    assert view.read_only is True
    user.has_perm.assert_not_called()


def test_V2_181_C2_02_existing_object_true_branch():
    """Phủ nhánh L523→L525 (False), L525→L526 (True)."""
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.update_review", review)


def test_V2_181_C2_03_object_none_false_branch():
    """Phủ nhánh L523→L525 (False), L525→L529 (False do object=None)."""
    view, user, submission = _make_view(
        is_speaker=False, obj=None, get_obj_val=None, has_perm_val=False
    )

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.review_submission", submission)


def test_V2_181_C2_04_object_adding_false_branch():
    """Phủ nhánh L523→L525 (False), L525→L529 (False do _state.adding=True)."""
    review = SimpleNamespace(_state=SimpleNamespace(adding=True))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.review_submission", review)
```
