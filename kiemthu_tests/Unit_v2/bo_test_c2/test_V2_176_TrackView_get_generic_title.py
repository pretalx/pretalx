from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.cfp import TrackView


def test_V2_176_C2_01_instance_truthy_branch():
    """Phủ nhánh L722→L723 (True)."""
    view = SimpleNamespace(action="create")
    instance = SimpleNamespace(name="AI")

    result = TrackView.get_generic_title(view, instance=instance)

    assert str(result) == str(
        phrases.submission.track
        + f" {phrases.base.quotation_open}AI{phrases.base.quotation_close}"
    )


def test_V2_176_C2_02_instance_none_action_create_branch():
    """Phủ nhánh L722→L727 (False), L727→L728 (True)."""
    view = SimpleNamespace(action="create")

    result = TrackView.get_generic_title(view)

    assert str(result) == "New track"


def test_V2_176_C2_03_instance_none_action_other_branch():
    """Phủ nhánh L722→L727 (False), L727→L729 (False)."""
    view = SimpleNamespace(action="list")

    result = TrackView.get_generic_title(view)

    assert str(result) == "Tracks"
