# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-347` (`ReviewSubmissionDelete.action_object_name`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 756–759)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_347_ReviewSubmissionDelete_action_object_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-347-WB-01 | `START → 1 → 2 → EXIT` | L757→L758 (Đúng) |
| P2 | V2-347-WB-02 | `START → 1 → 3 → EXIT` | L757→L759 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-347-WB-01 | P1 | `test_c2_branch_L757_to_L758_true` | view = ReviewSubmissionDelete(); view.object = SimpleNamespace(user=SimpleNamespace(pk=10, get_display_name=lambda: 'Jane'…; view.request = SimpleNamespace(user=SimpleNamespace(pk=20)) | assert str(view.action_object_name()) == "Jane's review" | L757→L758 (Đúng) | Pass |
| V2-347-WB-02 | P2 | `test_c2_branch_L757_to_L759_false_same_user_and_none` | user = SimpleNamespace(pk=10, get_display_name=lambda: 'Jane'); view_same = ReviewSubmissionDelete(); view_same.object = SimpleNamespace(user=user) (+4 thiết lập) | assert str(view_same.action_object_name()) == 'Your review'; assert str(view_none.action_object_name()) == 'Your review' | L757→L759 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_347_ReviewSubmissionDelete_action_object_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_347_ReviewSubmissionDelete_action_object_name.py
# V2-347 (ReviewSubmissionDelete.action_object_name) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.views.review import ReviewSubmissionDelete

pytestmark = pytest.mark.unit


def test_c2_branch_L757_to_L758_true():
    """Phủ nhánh L757->L758 (Đúng): self.object truthy và self.object.user != self.request.user."""
    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=SimpleNamespace(pk=10, get_display_name=lambda: "Jane"))
    view.request = SimpleNamespace(user=SimpleNamespace(pk=20))

    assert str(view.action_object_name()) == "Jane's review"


def test_c2_branch_L757_to_L759_false_same_user_and_none():
    """Phủ nhánh L757->L759 (Sai): cả khi self.object is None và khi user trùng nhau."""
    user = SimpleNamespace(pk=10, get_display_name=lambda: "Jane")

    view_same = ReviewSubmissionDelete()
    view_same.object = SimpleNamespace(user=user)
    view_same.request = SimpleNamespace(user=user)
    assert str(view_same.action_object_name()) == "Your review"

    view_none = ReviewSubmissionDelete()
    view_none.object = None
    view_none.request = SimpleNamespace(user=user)
    assert str(view_none.action_object_name()) == "Your review"
```
