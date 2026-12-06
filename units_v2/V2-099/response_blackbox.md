# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-099` (`has_reviewer_access`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_099_has_reviewer_access.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User | P1: người dùng đã đăng nhập (is_anonymous=False) | P2: None hoặc is_anonymous=True → False |
| Obj | P1: trực tiếp có .event hợp lệ; P2: đối tượng bọc có .submission chứa .event hợp lệ | P3: obj.event là None hoặc ném AttributeError/ObjectDoesNotExist → False |
| Event.active_review_phase | P1: proposal_visibility == "all"; P2: proposal_visibility == "assigned" (khác "all") | P3: None → False |
| User.get_permissions_for_event(event) | P1: chứa "is_reviewer" | P2: không chứa "is_reviewer" → False |
| User.get_reviewer_tracks(event) | P1: None (tất cả track → True); P2: tập chứa obj.track_id → True; P3: tập không chứa obj.track_id → False | — |
| Obj.assigned_reviewers.all() | P1: chứa user → True; P2: không chứa user → False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-099-BB-01` | Phân hoạch | user: P2 (None và is_anonymous=True) | obj hợp lệ | has_reviewer_access(None, obj) và has_reviewer_access(anon_user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-02` | Phân hoạch | user: P1; obj: P3 (event ném ObjectDoesNotExist / None) | obj ném ObjectDoesNotExist hoặc event=None | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-03` | Phân hoạch | user: P1; active_review_phase: P3 (None) | event.active_review_phase=None, perms={"is_reviewer"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-04` | Phân hoạch | user: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-05` | Phân hoạch | obj: P2 (bọc .submission); phase: P1 ("all"); reviewer_tracks: P1 (None) | wrapper.submission=sub, proposal_visibility="all", reviewer_tracks=None | has_reviewer_access(user, wrapper) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-06` | Phân hoạch | phase: P1 ("all"); reviewer_tracks: P2 (chứa track_id) & P3 (không chứa track_id) | sub.track_id=3, reviewer_tracks=[3, 4] / [1, 2] | has_reviewer_access(user, sub) | True khi 3 in [3, 4], False khi 3 not in [1, 2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-07` | Phân hoạch | phase: P2 ("assigned"); assigned_reviewers: P1 (có user) & P2 (không có user) | proposal_visibility="assigned" | has_reviewer_access(user, sub) | True khi user nằm trong assigned_reviewers.all(), ngược lại False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_099_has_reviewer_access.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_099_has_reviewer_access.py
"""V2-099 (has_reviewer_access) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, obj, event.active_review_phase, user.get_permissions_for_event(event), user.get_reviewer_tracks(event), obj.assigned_reviewers.all()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import ObjectDoesNotExist

from pretalx.submission.rules import has_reviewer_access

pytestmark = pytest.mark.unit

def _make_user(*, is_anonymous=False, perms=None, tracks=None):
    return SimpleNamespace(
        is_anonymous=is_anonymous,
        get_permissions_for_event=MagicMock(return_value=set() if perms is None else set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )

def _make_submission(*, visibility="all", track_id=3, assigned=()):
    phase = None if visibility is None else SimpleNamespace(proposal_visibility=visibility)
    event = SimpleNamespace(active_review_phase=phase)
    return SimpleNamespace(
        event=event,
        track_id=track_id,
        assigned_reviewers=SimpleNamespace(all=lambda: list(assigned)),
    )

def test_V2_099_BB_01_none_or_anonymous_user_returns_false():
    sub = _make_submission()
    assert has_reviewer_access(None, sub) is False
    assert has_reviewer_access(_make_user(is_anonymous=True, perms={"is_reviewer"}), sub) is False

def test_V2_099_BB_02_missing_or_raising_event_returns_false():
    user = _make_user(perms={"is_reviewer"})

    class RaisingObj:
        @property
        def event(self):
            raise ObjectDoesNotExist()

    assert has_reviewer_access(user, RaisingObj()) is False
    assert has_reviewer_access(user, SimpleNamespace(event=None)) is False

def test_V2_099_BB_03_no_active_review_phase_returns_false():
    user = _make_user(perms={"is_reviewer"})
    sub = _make_submission(visibility=None)
    assert has_reviewer_access(user, sub) is False

def test_V2_099_BB_04_without_reviewer_permission_returns_false():
    user = _make_user(perms={"is_orga"})
    sub = _make_submission(visibility="all")
    assert has_reviewer_access(user, sub) is False

def test_V2_099_BB_05_wrapper_object_all_visibility_unrestricted_tracks_returns_true():
    user = _make_user(perms={"is_reviewer"}, tracks=None)
    sub = _make_submission(visibility="all")
    wrapper = SimpleNamespace(submission=sub)
    assert has_reviewer_access(user, wrapper) is True

def test_V2_099_BB_06_all_visibility_track_membership():
    sub = _make_submission(visibility="all", track_id=3)
    user_in = _make_user(perms={"is_reviewer"}, tracks=[3, 4])
    user_out = _make_user(perms={"is_reviewer"}, tracks=[1, 2])
    assert has_reviewer_access(user_in, sub) is True
    assert has_reviewer_access(user_out, sub) is False

def test_V2_099_BB_07_assigned_visibility_checks_assigned_reviewers():
    user = _make_user(perms={"is_reviewer"})
    sub_assigned = _make_submission(visibility="assigned", assigned=[user])
    sub_unassigned = _make_submission(visibility="assigned", assigned=[])
    assert has_reviewer_access(user, sub_assigned) is True
    assert has_reviewer_access(user, sub_unassigned) is False
```
