# V2-258 (ActionsColumn.__init__) — Bộ test Biên & Cận biên
import pytest
from pretalx.common.tables.columns import ActionsColumn


pytestmark = pytest.mark.unit


def test_V2_258_BB_05():
    col = ActionsColumn(actions={})
    assert col.actions == {}
    assert col.orderable is False


def test_V2_258_BB_06():
    col = ActionsColumn(actions={"send": {"url": "urls.mail"}})
    assert len(col.actions) == 1
    assert col.actions["send"]["url"] == "urls.mail"
    assert col.actions["send"]["icon"] == "envelope"


def test_V2_258_BB_07():
    col = ActionsColumn(
        actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}}
    )
    assert len(col.actions) == 2
    assert col.actions["copy"]["color"] == "primary"
    assert col.actions["copy"]["icon"] == "copy"
    assert col.actions["custom"] == {"icon": "star"}
