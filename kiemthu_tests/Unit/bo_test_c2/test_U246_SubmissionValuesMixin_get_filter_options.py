# U246 (SubmissionValuesMixin.get_filter_options) — Bộ test Hộp trắng (C2)
from decimal import Decimal
from types import SimpleNamespace
import pytest
from pretalx.orga.tables import submission as submission_tables
from pretalx.orga.tables.submission import ReviewTable, SubmissionValuesMixin


pytestmark = pytest.mark.unit

def _patch_review_table_init(monkeypatch):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = list(kwargs.get("exclude", []))
        self.for_export = kwargs.get("for_export", False)
        self.filterset = kwargs.get("filterset", None)
        self.extra_columns = kwargs.get("extra_columns", [])

    monkeypatch.setattr(SubmissionValuesMixin, "__init__", fake_super_init)
    monkeypatch.setattr(
        submission_tables, "render_to_string", lambda template, ctx: "<th>Actions</th>"
    )


@pytest.mark.parametrize(
    ("user", "only_reviewer", "expected_limit"),
    (
        (None, False, False),
        (SimpleNamespace(pk=None), False, False),
        (SimpleNamespace(pk=1, has_perm=lambda perm, ev: True), False, False),
        (
            SimpleNamespace(
                pk=2,
                has_perm=lambda perm, ev: False,
                get_reviewer_tracks=lambda ev: ["Track A"],
            ),
            True,
            True,
        ),
    ),
)
def test_submission_values_mixin_get_filter_options(
    monkeypatch, user, only_reviewer, expected_limit
):
    class _BaseTable:
        @classmethod
        def get_filter_options(cls, event, usr):
            return {"base": True}

    class _DummyTable(SubmissionValuesMixin, _BaseTable):
        pass

    monkeypatch.setattr(
        submission_tables, "is_only_reviewer", lambda usr, ev: only_reviewer
    )
    event = SimpleNamespace(pk=10)

    options = _DummyTable.get_filter_options(event, user)

    assert options["base"] is True
    assert "can_view_speakers" in options
    if expected_limit:
        assert options["limit_tracks"] == ["Track A"]
    else:
        assert "limit_tracks" not in options
