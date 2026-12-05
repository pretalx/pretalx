# U259 (TalkSlotOrgaSerializer.validate_description) — Bộ test Phân hoạch
import pytest
from rest_framework.exceptions import ValidationError
from pretalx.api.serializers.schedule import TalkSlotOrgaSerializer
from tests.factories import EventFactory, RoomFactory, SubmissionFactory, TalkSlotFactory


@pytest.mark.django_db
def test_U259_BB_01():
    ser = TalkSlotOrgaSerializer()
    assert ser.validate_description("Coffee break") == "Coffee break"


@pytest.mark.django_db
def test_U259_BB_02():
    event = EventFactory()
    slot = TalkSlotFactory(
        submission=None, room=RoomFactory(event=event), schedule=event.wip_schedule
    )
    ser = TalkSlotOrgaSerializer(instance=slot)
    assert ser.validate_description("") == ""


@pytest.mark.django_db
def test_U259_BB_03():
    slot = TalkSlotFactory(submission=SubmissionFactory())
    ser = TalkSlotOrgaSerializer(instance=slot)
    with pytest.raises(
        ValidationError,
        match="Description can only be edited if there is no submission associated with the slot. Otherwise, update the submission abstract.",
    ):
        ser.validate_description("New text")
