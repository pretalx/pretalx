from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import signed_up_submission_codes


def test_V2_380_C2_L392_true_anonymous_user(monkeypatch):
    """Phủ nhánh L392->L393 (Đúng): user.is_anonymous là True."""
    stub_fn = MagicMock()
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    result = signed_up_submission_codes(
        SimpleNamespace(slug="e"), SimpleNamespace(is_anonymous=True)
    )
    assert result == set()
    stub_fn.assert_not_called()


def test_V2_380_C2_L392_false_authenticated_user(monkeypatch):
    """Phủ nhánh L392->L394 (Sai): user.is_anonymous là False."""
    distinct_mock = MagicMock(return_value=["CODE1", "CODE2"])
    values_list_mock = MagicMock(return_value=SimpleNamespace(distinct=distinct_mock))
    stub_fn = MagicMock(return_value=SimpleNamespace(values_list=values_list_mock))
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="e")
    user = SimpleNamespace(is_anonymous=False)

    result = signed_up_submission_codes(event, user)
    assert result == {"CODE1", "CODE2"}
    stub_fn.assert_called_once_with(event, user)
    values_list_mock.assert_called_once_with("code", flat=True)
    distinct_mock.assert_called_once_with()
