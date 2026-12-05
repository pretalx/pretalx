# U392 (propagate_default_duration) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.submission.domain import submission_type as submission_type_domain


pytestmark = pytest.mark.unit


def test_propagate_default_duration_updates_matching_submissions(monkeypatch):
    updated = []
    monkeypatch.setattr(
        submission_type_domain,
        "update_duration",
        lambda submission: updated.append(submission),
    )
    sub1 = SimpleNamespace(pk=1)
    sub2 = SimpleNamespace(pk=2)

    class _Query:
        def __init__(self, items):
            self._items = items
            self.selected_related = None
            self.filter_kwargs = None

        def select_related(self, *fields):
            self.selected_related = fields
            return self

        def filter(self, **kwargs):
            self.filter_kwargs = kwargs
            return self._items

    query = _Query([sub1, sub2])
    sub_type = SimpleNamespace(submissions=query)

    submission_type_domain.propagate_default_duration(sub_type)

    assert query.selected_related == ("event", "submission_type")
    assert query.filter_kwargs == {"duration__isnull": True}
    assert updated == [sub1, sub2]
