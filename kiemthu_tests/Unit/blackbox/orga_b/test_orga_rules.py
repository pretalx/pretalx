import pytest

from pretalx.orga.rules import can_view_speaker_names
from tests.factories import SubmissionFactory, UserFactory


def set_phase(event, active=True, can_see=True):
    if not active:
        event.review_phases.update(is_active=False)
        return
    phase = event.active_review_phase
    phase.can_see_speaker_names = can_see
    phase.save()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "hides, active, can_see, expected",
    [
        (None, True, False, False),
        ([True], True, True, False),
        ([False], False, True, False),
        (None, True, True, True),
        ([False], True, True, True),
        ([True, False], True, True, True),
    ],
    ids=[f"U213-BB-0{i}" for i in range(1, 7)],
)
def test_can_view_speaker_names(event, make_reviewer, hides, active, can_see, expected):
    user = UserFactory()
    for hide in hides or []:
        make_reviewer(user=user, force_hide_speaker_names=hide)
    set_phase(event, active, can_see)
    sub = SubmissionFactory(event=event)
    assert can_view_speaker_names(user, sub) is expected
