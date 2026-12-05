"""V2-258 (ActionsColumn.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): actions
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs (exclude_from_export), `kwargs` (`exclude_from_export`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import copy
import pytest
from pretalx.common.tables.columns import ActionsColumn

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_258_BB_01():
    col = ActionsColumn(actions={})
    assert col.orderable is False
    assert col.exclude_from_export is True
    assert col.actions == {}

def test_V2_258_BB_02():
    original_copy = copy.deepcopy(ActionsColumn.default_actions["copy"])
    col = ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}})
    assert col.actions["copy"]["url"] == "urls.custom"
    assert col.actions["copy"]["icon"] == "link"
    assert col.actions["copy"]["color"] == original_copy["color"]
    assert col.actions["copy"]["permission"] == original_copy["permission"]
    assert ActionsColumn.default_actions["copy"] == original_copy

def test_V2_258_BB_03():
    col = ActionsColumn(
        actions={"archive": {"icon": "archive", "url": "urls.archive"}},
        exclude_from_export=False,
    )
    assert col.exclude_from_export is False
    assert col.orderable is False
    assert col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}}

@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: tham số mặc định actions=None nhưng không kiểm tra None trước khi gọi actions.items(), gây AttributeError",
)
def test_V2_258_BB_04():
    col = ActionsColumn()
    assert col.actions == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
