from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.cfp import TrackView


def test_V2_176_BB_01_with_instance_returns_quoted_track_name():
    view = SimpleNamespace(action="update")
    instance = SimpleNamespace(name="Security")

    result = TrackView.get_generic_title(view, instance=instance)

    expected = (
        phrases.submission.track
        + f" {phrases.base.quotation_open}Security{phrases.base.quotation_close}"
    )
    assert str(result) == str(expected)


def test_V2_176_BB_02_no_instance_create_action_returns_new_track():
    view = SimpleNamespace(action="create")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "New track"


def test_V2_176_BB_03_no_instance_other_action_returns_tracks():
    view = SimpleNamespace(action="list")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "Tracks"
