from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import ReviewTable


def test_v2_319_c2_branch_true_no_user(monkeypatch):
    """Phủ nhánh L754->L755 (True): self.request_user là None."""
    objects_mock = MagicMock()
    objects_mock.none.return_value = []
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    table = ReviewTable.__new__(ReviewTable)
    table.request_user = None
    table.event = SimpleNamespace()

    assert table.submissions_reviewed == []
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()


def test_v2_319_c2_branch_true_user_without_pk(monkeypatch):
    """Phủ nhánh L754->L755 (True): self.request_user có pk falsy."""
    objects_mock = MagicMock()
    objects_mock.none.return_value = []
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=None)
    table.event = SimpleNamespace()

    assert table.submissions_reviewed == []
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()


def test_v2_319_c2_branch_false_authenticated_user(monkeypatch):
    """Phủ nhánh L754->L756 (False): self.request_user và pk đều truthy."""
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = [7, 8]
    objects_mock = MagicMock()
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    user = SimpleNamespace(pk=5)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == [7, 8]
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)
