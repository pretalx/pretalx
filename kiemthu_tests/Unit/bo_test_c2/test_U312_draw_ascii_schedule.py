# U312 (draw_ascii_schedule) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace
import pytest
from pretalx.agenda.views import ascii as ascii_schedule
from pretalx.common.text.console import UD, get_separator


pytestmark = pytest.mark.unit

def _talk(*, title="Talk", speaker_names="", locale="en", duration=20, pk=1):
    submission = SimpleNamespace(
        title=title,
        display_speaker_names=speaker_names,
        content_locale=locale,
    )
    return SimpleNamespace(
        submission=submission,
        description="Break",
        duration=duration,
        pk=pk,
    )


@pytest.mark.parametrize(
    ("output_format", "expected"),
    (("list", "list output"), ("table", "grid output")),
)
def test_draw_ascii_schedule_selects_output_renderer(
    monkeypatch, output_format, expected
):
    calls = []

    def draw_list(data):
        calls.append(("list", data))
        return "list output"

    def draw_grid(data, col_width):
        calls.append(("grid", data, col_width))
        return "grid output"

    monkeypatch.setattr(ascii_schedule, "draw_schedule_list", draw_list)
    monkeypatch.setattr(ascii_schedule, "draw_schedule_grid", draw_grid)

    result = ascii_schedule.draw_ascii_schedule([], output_format=output_format)

    assert result == expected
    if output_format == "list":
        assert calls == [("list", [])]
    else:
        assert calls == [("grid", [], 20)]
