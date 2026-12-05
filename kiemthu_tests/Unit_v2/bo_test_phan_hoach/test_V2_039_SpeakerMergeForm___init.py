"""V2-039 (SpeakerMergeForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: giá trị các field MERGE_PROFILE_FIELDS, locale, profile_picture_id, availabilities, answers cho câu hỏi speaker active (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U037 (SpeakerMergeForm.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.person.interfaces.forms.profile import (
    SpeakerAvailabilityForm,
    SpeakerMergeForm,
    SpeakerProfileForm,
)
from pretalx.person.interfaces.forms.widgets import BiographyWidget
from tests.factories import (
    AnswerFactory,
    AvailabilityFactory,
    EventFactory,
    ProfilePictureFactory,
    QuestionFactory,
    SpeakerFactory,
    UserFactory,
)


def _event(locales=("en", "de"), availabilities=False):
    event = EventFactory(locales=list(locales), locale="en")
    if availabilities:
        event.cfp.fields["availabilities"] = {"visibility": "optional"}
        event.cfp.save()
    return event

def _avail_form(event, speaker, valid=True):
    start = f"{event.date_from}T10:00:00"
    end = f"{event.date_from}T12:00:00"
    data = {"availabilities": '{"availabilities": [{"start": "%s", "end": "%s"}]}' % (start, end)}
    form = SpeakerAvailabilityForm(data=data, event=event, speaker=speaker)
    if valid:
        assert form.is_valid(), form.errors
    return form

def _items(form):
    return {item["field"].name: item for item in form.items}


@pytest.mark.django_db
def test_U037_BB_01():
    event = _event()
    merged = SpeakerFactory(event=event, user=None, name="M", locale="de",
                            biography="bio", email="m@x.org")
    survivor = SpeakerFactory(event=event, name="S")
    survivor.profile_picture = ProfilePictureFactory(user=survivor.user)
    survivor.save()
    AvailabilityFactory(person=merged, event=event)
    q1 = QuestionFactory(event=event, target="speaker", active=True)
    AnswerFactory(question=q1, speaker=merged, submission=None, answer="X")
    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))
    assert items["name"]["merged"] == "M"
    assert items["locale"]["merged"] == "Deutsch"
    assert items["biography"]["kind"] == "markdown"
    assert {items[k]["kind"] for k in ("name", "email", "locale")} == {"text"}
    assert items["picture"]["kind"] == "picture"
    assert items["picture"]["merged"] is None
    assert len(items["availability"]["merged"]) == 1
    assert items["availability"]["survivor"] == []
    q_item = items[f"question_{q1.pk}"]
    assert (q_item["label"], q_item["merged"], q_item["survivor"]) == (q1.question, "X", "")


@pytest.mark.django_db
def test_U037_BB_02():
    event = _event()
    merged = SpeakerFactory(event=event, user=None, name="M", locale="fr",
                            biography="bio", email="m@x.org")
    survivor = SpeakerFactory(event=event, name=None)
    q2 = QuestionFactory(event=event, target="speaker", active=True)
    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))
    assert list(items) == ["name", "biography", "email", "locale"]
    assert items["name"]["survivor"] == ""
    assert items["locale"]["merged"] == "fr"
    assert not {"picture", "availability", f"question_{q2.pk}"} & set(items)
