"""V2-258 (ActionsColumn.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `actions` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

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
