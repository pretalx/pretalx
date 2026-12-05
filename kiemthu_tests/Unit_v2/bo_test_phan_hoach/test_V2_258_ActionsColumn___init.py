"""V2-258 (ActionsColumn.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `actions`, `kwargs` (`exclude_from_export`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-258 (ActionsColumn.__init__) — Bộ test Phân hoạch
import copy
import pytest
from pretalx.common.tables.columns import ActionsColumn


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
