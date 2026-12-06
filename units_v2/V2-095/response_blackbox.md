# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-095` (`submissions_for_reviewer`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_095_submissions_for_reviewer.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: False (đã đăng nhập); P2: True (ẩn danh → trả về none()) | — |
| User.get_permissions_for_event(event) | P1: chứa "is_reviewer"; P2: không chứa "is_reviewer" → trả về none() | — |
| Event.active_review_phase | P1: None (dùng event.submissions.none()); P2: proposal_visibility == "assigned" → lọc is_assigned__gte=1; P3: proposal_visibility == "all" (khác "assigned") | — |
| User.get_reviewer_tracks(event) | P1: None (không lọc track); P2: danh sách track (lọc track__in=reviewer_tracks) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-095-BB-01` | Phân hoạch | is_anonymous: P2 (True) | user.is_anonymous=True | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-02` | Phân hoạch | is_anonymous: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-03` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P1 (None); reviewer_tracks: P1 (None) | active_review_phase=None, reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Chuyển sang event.submissions.none(), gọi exclude(speakers__user=user) và annotate_assigned_reviews, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-04` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P2 ("assigned") | phase.proposal_visibility="assigned" | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(is_assigned__gte=1); không gọi get_reviewer_tracks | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-05` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P2 ([t1]) | phase.proposal_visibility="all", reviewer_tracks=[t1] | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(track__in=[t1]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-06` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P1 (None) | phase.proposal_visibility="all", reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, trả về queryset không gọi filter | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_095_submissions_for_reviewer.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_095_submissions_for_reviewer.py
"""V2-095 (submissions_for_reviewer) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_anonymous, user.get_permissions_for_event(event), event.active_review_phase, user.get_reviewer_tracks(event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.submission.domain.queries import submission as sub_query_module

from pretalx.submission.domain.queries.submission import submissions_for_reviewer

pytestmark = pytest.mark.unit

class ChainQuerySet:
    def __init__(self, name="qs"):
        self.name = name
        self.ops = []

    def exclude(self, **kwargs):
        self.ops.append(("exclude", kwargs))
        return self

    def filter(self, **kwargs):
        self.ops.append(("filter", kwargs))
        return self

def _make_event(phase=None):
    empty_qs = ChainQuerySet("empty")
    return (
        SimpleNamespace(
            active_review_phase=phase,
            submissions=SimpleNamespace(none=MagicMock(return_value=empty_qs)),
        ),
        empty_qs,
    )

def _make_user(*, is_anonymous=False, perms=None, tracks=None):
    return SimpleNamespace(
        is_anonymous=is_anonymous,
        get_permissions_for_event=MagicMock(return_value=set() if perms is None else set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )

def test_V2_095_BB_01_anonymous_user_returns_none():
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=True, perms={"is_reviewer"})

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert qs.ops == []

def test_V2_095_BB_02_user_without_reviewer_permission_returns_none():
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=False, perms={"is_orga"})

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert qs.ops == []

def test_V2_095_BB_03_no_active_review_phase_uses_empty_queryset(monkeypatch):
    qs = ChainQuerySet("input")
    event, empty_qs = _make_event(phase=None)
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=None)
    annotate_mock = MagicMock(side_effect=lambda q, e, u: q)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", annotate_mock)

    res = submissions_for_reviewer(qs, event, user)

    assert res is empty_qs
    assert empty_qs.ops == [("exclude", {"speakers__user": user})]
    annotate_mock.assert_called_once_with(empty_qs, event, user)

def test_V2_095_BB_04_assigned_visibility_filters_is_assigned(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="assigned"))
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=["t1"])
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"is_assigned__gte": 1}),
    ]
    user.get_reviewer_tracks.assert_not_called()

def test_V2_095_BB_05_all_visibility_with_reviewer_tracks_filters_track(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    tracks = [SimpleNamespace(pk=1)]
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=tracks)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"track__in": tracks}),
    ]

def test_V2_095_BB_06_all_visibility_with_none_tracks_returns_unfiltered_tracks(monkeypatch):
    qs = ChainQuerySet("input")
    event, _ = _make_event(phase=SimpleNamespace(proposal_visibility="all"))
    user = _make_user(is_anonymous=False, perms={"is_reviewer"}, tracks=None)
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [("exclude", {"speakers__user": user})]
```
