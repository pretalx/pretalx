from types import SimpleNamespace

from django.utils import translation

from pretalx.common.text.phrases import phrases
from pretalx.submission.models.submission import Submission


def test_V2_393_BB_01_without_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Intro to Python",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}Intro to Python{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected


def test_V2_393_BB_02_with_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Intro to Python",
            sorted_speakers=[SimpleNamespace(name="Alice")],
            display_speaker_names="Alice, Bob",
        )
        quoted = f"{phrases.base.quotation_open}Intro to Python{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == f"{quoted} by Alice, Bob"


def test_V2_393_BB_03_empty_title_without_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected
