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
