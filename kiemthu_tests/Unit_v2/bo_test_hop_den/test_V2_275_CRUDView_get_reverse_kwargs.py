"""V2-275 (CRUDView.get_reverse_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, self.lookup_field, action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
