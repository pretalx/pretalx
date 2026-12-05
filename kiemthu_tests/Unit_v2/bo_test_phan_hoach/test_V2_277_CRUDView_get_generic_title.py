"""V2-277 (CRUDView.get_generic_title) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: instance, self.model._meta.object_name (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-277 (CRUDView.get_generic_title) — Bộ test Phân hoạch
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
