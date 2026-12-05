# U259 (TalkSlotOrgaSerializer.validate_description) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from rest_framework.exceptions import ValidationError
from pretalx.api.serializers.schedule import TalkSlotOrgaSerializer


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "instance",
    (
        None,
        SimpleNamespace(submission=None),
    ),
)
def test_talk_slot_orga_serializer_validate_description_allows_break_slot(instance):
    serializer = TalkSlotOrgaSerializer(instance=instance)

    assert serializer.validate_description("Coffee break") == "Coffee break"


def test_talk_slot_orga_serializer_validate_description_rejects_submission_slot():
    serializer = TalkSlotOrgaSerializer(
        instance=SimpleNamespace(submission=SimpleNamespace(code="ABC"))
    )

    with pytest.raises(ValidationError) as exc_info:
        serializer.validate_description("Edited")

    assert "no submission associated with the slot" in str(exc_info.value)
