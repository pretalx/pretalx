from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.organiser import TeamView


def test_V2_180_C2_01_instance_truthy_branch():
    """Phủ nhánh L91→L92 (True)."""
    view = SimpleNamespace(action="create")
    instance = SimpleNamespace(name="Core")

    result = TeamView.get_generic_title(view, instance=instance)

    assert str(result) == str(
        phrases.orga.team
        + f" {phrases.base.quotation_open}Core{phrases.base.quotation_close}"
    )


def test_V2_180_C2_02_instance_none_action_create_branch():
    """Phủ nhánh L91→L96 (False), L96→L97 (True)."""
    view = SimpleNamespace(action="create")

    result = TeamView.get_generic_title(view)

    assert str(result) == "New team"


def test_V2_180_C2_03_instance_none_action_other_branch():
    """Phủ nhánh L91→L96 (False), L96→L98 (False)."""
    view = SimpleNamespace(action="list")

    result = TeamView.get_generic_title(view)

    assert str(result) == "Teams"
