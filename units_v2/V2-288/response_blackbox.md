# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-288` (`speaker_access_events_for_user`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/queries/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_288_speaker_access_events_for_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_administrator | P1: True (quản trị hệ thống) → trả về Event.objects.all(), không truy vấn user.teams; P2: False (người dùng thường) → lọc Event theo quyền submission và reviewer của user.teams.all() và gọi .distinct() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-288-BB-01` | Phân hoạch | user.is_administrator: P1 (True) | Stub Event.objects.all() trả về all_events_qs, user.teams.all là mock | speaker_access_events_for_user(user=admin_user) | Trả về all_events_qs; không gọi user.teams.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-288-BB-02` | Phân hoạch | user.is_administrator: P2 (False) | Stub Event.objects.filter và user.teams.all() | speaker_access_events_for_user(user=normal_user) | Gọi user.teams.all(), lọc nhóm submission & reviewer, gọi Event.objects.filter(...).values('pk') và Event.objects.filter(...).distinct(), trả về QuerySet kết quả | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_288_speaker_access_events_for_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_288_speaker_access_events_for_user.py
"""V2-288 (speaker_access_events_for_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_administrator
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.event.domain.queries.team as team_queries

from pretalx.event.domain.queries.team import speaker_access_events_for_user

def test_V2_288_BB_01_admin_returns_all_events(monkeypatch):
    all_qs = object()
    fake_event = SimpleNamespace(
        objects=SimpleNamespace(all=MagicMock(return_value=all_qs), filter=MagicMock())
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)

    teams_mgr = SimpleNamespace(all=MagicMock())
    admin_user = SimpleNamespace(is_administrator=True, teams=teams_mgr)

    result = speaker_access_events_for_user(user=admin_user)

    assert result is all_qs
    fake_event.objects.all.assert_called_once_with()
    fake_event.objects.filter.assert_not_called()
    teams_mgr.all.assert_not_called()

def test_V2_288_BB_02_non_admin_filters_by_submission_and_reviewer_teams(monkeypatch):
    reviewer_pks_qs = [10]
    final_qs = object()

    reviewer_filter_result = MagicMock()
    reviewer_filter_result.values.return_value = reviewer_pks_qs
    final_filter_result = MagicMock()
    final_filter_result.distinct.return_value = final_qs

    event_filter_mock = MagicMock(
        side_effect=[reviewer_filter_result, final_filter_result]
    )
    fake_event = SimpleNamespace(
        objects=SimpleNamespace(all=MagicMock(), filter=event_filter_mock)
    )
    monkeypatch.setattr(team_queries, "Event", fake_event)

    sub_all_qs = MagicMock()
    sub_all_qs.values_list.return_value = [1]
    sub_limit_qs = MagicMock()
    sub_limit_qs.values_list.return_value = [2]
    rev_all_qs = MagicMock()
    rev_all_qs.values_list.return_value = [3]
    rev_limit_qs = MagicMock()
    rev_limit_qs.values_list.return_value = [4]

    reviewer_teams_qs = MagicMock()
    reviewer_teams_qs.filter.side_effect = [rev_all_qs, rev_limit_qs]

    teams_qs = MagicMock()
    teams_qs.filter.side_effect = [sub_all_qs, sub_limit_qs, reviewer_teams_qs]

    user = SimpleNamespace(
        is_administrator=False,
        teams=SimpleNamespace(all=MagicMock(return_value=teams_qs)),
    )

    result = speaker_access_events_for_user(user=user)

    assert result is final_qs
    user.teams.all.assert_called_once_with()
    assert teams_qs.filter.call_count == 3
    assert reviewer_teams_qs.filter.call_count == 2
    assert event_filter_mock.call_count == 2
    reviewer_filter_result.values.assert_called_once_with("pk")
    final_filter_result.distinct.assert_called_once_with()
```
