from types import SimpleNamespace

from django.utils import translation

from pretalx.common.text.phrases import phrases
from pretalx.submission.models.submission import Submission


def test_V2_393_C2_L591_true_no_speakers():
    """Phủ nhánh L591->L592 (Đúng): self.sorted_speakers rỗng."""
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Keynote",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected


def test_V2_393_C2_L591_false_with_speakers():
    """Phủ nhánh L591->L593 (Sai): self.sorted_speakers không rỗng."""
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Keynote",
            sorted_speakers=[object()],
            display_speaker_names="Ada Lovelace",
        )
        quoted = f"{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == f"{quoted} by Ada Lovelace"
