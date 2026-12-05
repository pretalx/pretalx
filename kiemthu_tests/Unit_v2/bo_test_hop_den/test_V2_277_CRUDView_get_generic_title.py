"""V2-277 (CRUDView.get_generic_title) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, self.model._meta.object_name
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.views.generic import CRUDView

class _NamedObject:
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return self.label

def test_V2_277_BB_01_truthy_instance_returns_str():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Room"))
    )
    assert CRUDView.get_generic_title(view, instance=_NamedObject("Main Hall")) == "Main Hall"

def test_V2_277_BB_02_none_instance_returns_model_object_name():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Room"))
    )
    assert CRUDView.get_generic_title(view) == "Room"

def test_V2_277_BB_03_falsy_instance_returns_model_object_name():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Track"))
    )
    assert CRUDView.get_generic_title(view, instance="") == "Track"
