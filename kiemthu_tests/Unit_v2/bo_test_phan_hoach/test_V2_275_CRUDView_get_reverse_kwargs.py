"""V2-275 (CRUDView.get_reverse_kwargs) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: instance, self.lookup_field, action (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-275 (CRUDView.get_reverse_kwargs) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView


@pytest.mark.parametrize(
    ("lookup_field", "action", "instance", "expected"),
    [
        ("pk", "update", SimpleNamespace(pk=42), {"pk": 42}),
        ("slug", "delete", SimpleNamespace(slug="room-a"), {"slug": "room-a"}),
        ("pk", "list", None, {}),
    ],
    ids=["V2-275-BB-01", "V2-275-BB-02", "V2-275-BB-03"],
)
def test_get_reverse_kwargs_valid(lookup_field, action, instance, expected):
    view = SimpleNamespace(lookup_field=lookup_field)
    assert CRUDView.get_reverse_kwargs(view, action, instance) == expected


def test_V2_275_BB_04_missing_lookup_field_raises_attribute_error():
    view = SimpleNamespace(lookup_field="slug")
    instance = SimpleNamespace(pk=1)
    with pytest.raises(AttributeError):
        CRUDView.get_reverse_kwargs(view, "update", instance)
