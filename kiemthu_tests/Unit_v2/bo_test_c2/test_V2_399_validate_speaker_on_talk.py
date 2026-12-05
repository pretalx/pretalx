# V2-399 (validate_speaker_on_talk) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.feedback import validate_speaker_on_talk


def _make_mock_talk(exists_result):
    filtered_qs = MagicMock()
    filtered_qs.exists.return_value = exists_result
    speakers_manager = MagicMock()
    speakers_manager.filter.return_value = filtered_qs
    return SimpleNamespace(speakers=speakers_manager)


def test_c2_branch_L9_to_L10_true_raises_validation_error():
    """Phủ nhánh L9→L10 (Đúng): talk truthy, speaker truthy, exists() == False."""
    talk = _make_mock_talk(exists_result=False)
    speaker = SimpleNamespace(pk=42)

    with pytest.raises(ValidationError) as exc_info:
        validate_speaker_on_talk(talk, speaker)

    talk.speakers.filter.assert_called_once_with(pk=42)
    talk.speakers.filter.return_value.exists.assert_called_once_with()
    assert exc_info.value.message_dict == {
        "speaker": ["This speaker is not a speaker of the given submission."]
    }


def test_c2_branch_L9_to_exit_false_speaker_exists():
    """Phủ nhánh L9→thoát hàm (Sai): talk truthy, speaker truthy, exists() == True."""
    talk = _make_mock_talk(exists_result=True)
    speaker = SimpleNamespace(pk=7)

    assert validate_speaker_on_talk(talk, speaker) is None
    talk.speakers.filter.assert_called_once_with(pk=7)
    talk.speakers.filter.return_value.exists.assert_called_once_with()


@pytest.mark.parametrize(
    ("talk", "speaker"),
    [
        (None, SimpleNamespace(pk=7)),
        (_make_mock_talk(exists_result=False), None),
    ],
    ids=["talk_is_none", "speaker_is_none"],
)
def test_c2_branch_L9_to_exit_false_short_circuit(talk, speaker):
    """Phủ nhánh L9→thoát hàm (Sai) do ngắn mạch khi talk hoặc speaker falsy."""
    assert validate_speaker_on_talk(talk, speaker) is None
    if talk is not None:
        talk.speakers.filter.assert_not_called()
