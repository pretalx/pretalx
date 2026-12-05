# U101 (get_line_parts) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.agenda.views.ascii import (
    draw_ascii_schedule,
    draw_dt_line,
    draw_grid_for_day,
    get_line_parts,
    talk_card,
)


def _talk(pk=1, title="Talk", speakers="Alice", locale="en", duration=30, start=None, end=None, room="A", description=""):
    sub = SimpleNamespace(title=title, display_speaker_names=speakers, content_locale=locale) if title is not None else None
    return SimpleNamespace(
        pk=pk,
        submission=sub,
        description=description,
        duration=duration,
        start=start,
        local_end=end,
        room=SimpleNamespace(name=room),
    )


@pytest.mark.parametrize('kwargs, expected', [(dict(start1=None, start2='t', end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['├']), (dict(start1=None, start2=None, end1='t', end2=None, run1=None, run2='t', fill_char='-'), ['┤']), (dict(start1='t', start2='t', end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┬']), (dict(start1=None, start2=None, end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['│']), (dict(start1=None, start2=None, end1=None, end2=None, run1=None, run2=None, fill_char=' '), [' '])], ids=['U101-BB-01', 'U101-BB-02', 'U101-BB-03', 'U101-BB-04', 'U101-BB-05'])
def test_get_line_parts(kwargs, expected):
    assert get_line_parts(**kwargs) == expected
