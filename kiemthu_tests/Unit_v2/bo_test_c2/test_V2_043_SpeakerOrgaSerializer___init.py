# U179 (SpeakerOrgaSerializer.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.serializers.speaker import SpeakerOrgaSerializer, SpeakerSerializer
from pretalx.submission.models import QuestionTarget


pytestmark = pytest.mark.unit

def _speaker_obj(answers):
    return SimpleNamespace(answers=SimpleNamespace(all=lambda: list(answers)))


def test_speaker_orga_serializer_init_without_event_keeps_availabilities():
    serializer = SpeakerOrgaSerializer(context={})

    assert "availabilities" in serializer.fields
    assert serializer.fields["availabilities"].required is False


@pytest.mark.parametrize(
    ("request_availabilities", "require_availabilities", "expected_present", "expected_required"),
    (
        (False, False, False, None),
        (True, False, True, False),
        (True, True, True, True),
    ),
)
def test_speaker_orga_serializer_init_configures_cfp_fields(
    request_availabilities,
    require_availabilities,
    expected_present,
    expected_required,
):
    cfp = SimpleNamespace(
        request_avatar=False,
        require_avatar=False,
        request_availabilities=request_availabilities,
        require_availabilities=require_availabilities,
    )
    event = SimpleNamespace(cfp=cfp)

    serializer = SpeakerOrgaSerializer(
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        }
    )

    assert ("availabilities" in serializer.fields) is expected_present
    if expected_present:
        assert serializer.fields["availabilities"].required is expected_required
