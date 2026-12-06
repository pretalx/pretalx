# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-374` (`apply_signup_capacity_defaults`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/domain/release.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_374_apply_signup_capacity_defaults.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Schedule | P1: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == True; P2: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == False | P3: schedule=None → AttributeError |
| User | P1: None (mặc định); P2: đối tượng user hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-374-BB-01` | Phân hoạch | schedule: P2 (attendee_signup=False); user: P1 | Stub Submission.objects.filter, annotate_requires_signup, apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_off, user=None) | Trả về None, không truy vấn Submission và không gọi apply_signup_capacity_changes | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-02` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P1 (None) | Stub queryset trả về [sub1(room_capacity=50)], stub apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_on, user=None) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 50)], user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-03` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P2 (user) | Stub queryset trả về [sub1(room_capacity=30), sub2(room_capacity=80)] | apply_signup_capacity_defaults(schedule_flag_on, user=user) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 30), (sub2, 80)], user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-04` | Phân hoạch | schedule: P3 (None); user: P1 | — | apply_signup_capacity_defaults(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_374_apply_signup_capacity_defaults.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_374_apply_signup_capacity_defaults.py
"""V2-374 (apply_signup_capacity_defaults) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): schedule, user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.schedule.domain import release as release_mod

from pretalx.schedule.domain.release import apply_signup_capacity_defaults

def _stub_query_pipeline(monkeypatch, submissions):
    chain_qs = MagicMock()
    chain_qs.select_related.return_value = chain_qs
    chain_qs.annotate.return_value = chain_qs
    chain_qs.distinct.return_value = chain_qs

    filter_mock = MagicMock(return_value=chain_qs)
    monkeypatch.setattr(release_mod, "Submission", SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)))

    annotated_qs = MagicMock()
    annotated_qs.filter.return_value = submissions
    annotate_fn = MagicMock(return_value=annotated_qs)
    monkeypatch.setattr(release_mod, "annotate_requires_signup", annotate_fn)

    apply_mock = MagicMock()
    monkeypatch.setattr(release_mod, "apply_signup_capacity_changes", apply_mock)
    return filter_mock, annotate_fn, annotated_qs, apply_mock

def test_V2_374_BB_01_flag_disabled_returns_early(monkeypatch):
    filter_mock, annotate_fn, _, apply_mock = _stub_query_pipeline(monkeypatch, [])
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=False))
    schedule = SimpleNamespace(event=event)

    result = apply_signup_capacity_defaults(schedule)

    assert result is None
    event.get_feature_flag.assert_called_once_with("attendee_signup")
    filter_mock.assert_not_called()
    annotate_fn.assert_not_called()
    apply_mock.assert_not_called()

def test_V2_374_BB_02_flag_enabled_default_user_none(monkeypatch):
    sub1 = SimpleNamespace(pk=1, room_capacity=50)
    _, _, annotated_qs, apply_mock = _stub_query_pipeline(monkeypatch, [sub1])
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=True))
    schedule = SimpleNamespace(event=event)

    apply_signup_capacity_defaults(schedule)

    annotated_qs.filter.assert_called_once_with(_annotated_requires_signup=True)
    apply_mock.assert_called_once_with(event, [(sub1, 50)], user=None)

def test_V2_374_BB_03_flag_enabled_with_user(monkeypatch):
    sub1 = SimpleNamespace(pk=1, room_capacity=30)
    sub2 = SimpleNamespace(pk=2, room_capacity=80)
    _, _, _, apply_mock = _stub_query_pipeline(monkeypatch, [sub1, sub2])
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=True))
    schedule = SimpleNamespace(event=event)
    user = SimpleNamespace(pk=9)

    apply_signup_capacity_defaults(schedule, user=user)

    apply_mock.assert_called_once_with(event, [(sub1, 30), (sub2, 80)], user=user)

def test_V2_374_BB_04_schedule_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        apply_signup_capacity_defaults(None)
```
