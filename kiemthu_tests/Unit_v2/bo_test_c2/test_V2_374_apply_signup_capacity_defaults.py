from types import SimpleNamespace
from unittest.mock import MagicMock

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
    return filter_mock, apply_mock


def test_V2_374_C2_branch_L124_true_feature_flag_off(monkeypatch):
    """Phủ nhánh L124→L125 (Đúng): feature flag attendee_signup tắt."""
    filter_mock, apply_mock = _stub_query_pipeline(monkeypatch, [])
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=False))
    schedule = SimpleNamespace(event=event)

    assert apply_signup_capacity_defaults(schedule) is None
    filter_mock.assert_not_called()
    apply_mock.assert_not_called()


def test_V2_374_C2_branch_L124_false_feature_flag_on(monkeypatch):
    """Phủ nhánh L124→L126 (Sai): feature flag attendee_signup bật (0, 1 và 2 submission)."""
    event = SimpleNamespace(get_feature_flag=MagicMock(return_value=True))
    schedule = SimpleNamespace(event=event)

    # 0 submissions
    _, apply_mock = _stub_query_pipeline(monkeypatch, [])
    apply_signup_capacity_defaults(schedule)
    apply_mock.assert_called_once_with(event, [], user=None)

    # 2 submissions
    s1 = SimpleNamespace(pk=1, room_capacity=10)
    s2 = SimpleNamespace(pk=2, room_capacity=20)
    _, apply_mock2 = _stub_query_pipeline(monkeypatch, [s1, s2])
    user = SimpleNamespace(pk=5)
    apply_signup_capacity_defaults(schedule, user=user)
    apply_mock2.assert_called_once_with(event, [(s1, 10), (s2, 20)], user=user)
