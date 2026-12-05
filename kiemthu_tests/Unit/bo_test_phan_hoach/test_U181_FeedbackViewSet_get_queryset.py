# U181 (FeedbackViewSet.get_queryset) — Bộ test Phân hoạch
import pytest
from pretalx.api.views.feedback import FeedbackViewSet
from tests.factories import EventFactory, FeedbackFactory, SubmissionFactory
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U181_BB_01():
    event = EventFactory()
    other = EventFactory()
    f1 = FeedbackFactory(talk=SubmissionFactory(event=event))
    f2 = FeedbackFactory(talk=SubmissionFactory(event=event))
    FeedbackFactory(talk=SubmissionFactory(event=other))
    user = make_orga_user(event=event)
    view = make_view(FeedbackViewSet, make_api_request(event=event, user=user))
    qs = view.get_queryset()
    assert set(qs) == {f1, f2}
    assert qs.query.select_related == {"talk": {"event": {}}, "speaker": {}}


@pytest.mark.django_db
@pytest.mark.parametrize(
    "expand, expected_talk_rel, expected_speaker_rel",
    [
        ("submission", {"submission_type": {}, "track": {}, "event": {}}, {}),
        ("speaker", {"event": {}}, {"user": {}, "profile_picture": {}}),
        ("submission.track,submission.submission_type", {"track": {}, "submission_type": {}, "event": {}}, {}),
        ("foo", {"event": {}}, {}),
    ],
    ids=["U181-BB-02", "U181-BB-03", "U181-BB-04", "U181-BB-05"],
)
def test_feedback_viewset_expand(expand, expected_talk_rel, expected_speaker_rel):
    event = EventFactory()
    FeedbackFactory(talk=SubmissionFactory(event=event))
    FeedbackFactory(talk=SubmissionFactory(event=event))
    user = make_orga_user(event=event)
    view = make_view(
        FeedbackViewSet,
        make_api_request(event=event, user=user, path=f"/?expand={expand}"),
    )
    qs = view.get_queryset()
    assert qs.count() == 2
    assert qs.query.select_related["talk"] == expected_talk_rel
    assert qs.query.select_related["speaker"] == expected_speaker_rel


@pytest.mark.django_db
def test_U181_BB_06():
    event = EventFactory()
    FeedbackFactory(talk=SubmissionFactory(event=event))
    view = make_view(FeedbackViewSet, make_api_request(event=event))
    assert view.get_queryset().count() == 0
