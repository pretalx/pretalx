from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.schedule import RoomView


def test_V2_183_C2_01_instance_truthy_branch():
    """Phủ nhánh L475→L476 (True)."""
    view = SimpleNamespace(action="create")
    instance = SimpleNamespace(name="Stage A")

    result = RoomView.get_generic_title(view, instance=instance)

    assert str(result) == f"Room {phrases.base.quotation_open}Stage A{phrases.base.quotation_close}"


def test_V2_183_C2_02_instance_none_action_create_branch():
    """Phủ nhánh L475→L480 (False), L480→L481 (True)."""
    view = SimpleNamespace(action="create")

    result = RoomView.get_generic_title(view)

    assert str(result) == "New room"


def test_V2_183_C2_03_instance_none_action_other_branch():
    """Phủ nhánh L475→L480 (False), L480→L482 (False)."""
    view = SimpleNamespace(action="list")

    result = RoomView.get_generic_title(view)

    assert str(result) == "Rooms"
