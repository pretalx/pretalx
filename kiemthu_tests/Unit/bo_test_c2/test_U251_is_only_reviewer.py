# U251 (is_only_reviewer) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.person import rules
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("user", "expected"),
    (
        (None, False),
        (SimpleNamespace(is_anonymous=True), False),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {"is_reviewer"},
            ),
            True,
        ),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {
                    "is_reviewer",
                    "can_change_submissions",
                },
            ),
            False,
        ),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {"can_change_event_settings"},
            ),
            False,
        ),
    ),
)
def test_is_only_reviewer_branches(user, expected):
    obj = SimpleNamespace(event=SimpleNamespace(pk=1))

    assert rules.is_only_reviewer(user, obj) is expected
