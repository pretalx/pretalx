"""V2-055 (FileCleanupMixin.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `kwargs["update_fields"]`, `pre_save_instance` (truy vấn DB), `self._state.adding` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-055 (FileCleanupMixin.save) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from pretalx.common.models.mixins import FileCleanupMixin

pytestmark = pytest.mark.unit


def _make_model(file_fields=("avatar",), adding=False, pre_save=None, new_vals=None):
    calls = {"super_save": 0, "get": 0, "cleanup": []}

    class _Base:
        def save(self, *args, **kwargs):
            calls["super_save"] += 1
            return "ok"

    class _Dummy(FileCleanupMixin, _Base):
        _file_fields = file_fields

        class objects:
            @staticmethod
            def get(pk):
                calls["get"] += 1
                if isinstance(pre_save, Exception):
                    raise pre_save
                return pre_save

        def _schedule_file_cleanup(self, field, path):
            calls["cleanup"].append((field, path))

    obj = _Dummy()
    obj.pk = 1
    obj._state = SimpleNamespace(adding=adding)
    for k, v in (new_vals or {}).items():
        setattr(obj, k, v)
    return obj, calls


def test_V2_055_BB_01_adding_true_skips_cleanup():
    obj, calls = _make_model(adding=True)
    assert obj.save() == "ok"
    assert calls["super_save"] == 1
    assert calls["get"] == 0
    assert calls["cleanup"] == []


def test_V2_055_BB_02_disjoint_update_fields_skips_cleanup():
    obj, calls = _make_model(adding=False)
    assert obj.save(update_fields=["name"]) == "ok"
    assert calls["super_save"] == 1
    assert calls["get"] == 0


def test_V2_055_BB_03_overlapping_update_fields_schedules_cleanup():
    pre = SimpleNamespace(avatar=SimpleNamespace(path="/old.png"))
    obj, calls = _make_model(
        adding=False,
        pre_save=pre,
        new_vals={"avatar": SimpleNamespace(path="/new.png")},
    )
    assert obj.save(update_fields=["avatar"]) == "ok"
    assert calls["cleanup"] == [("avatar", "/old.png")]


def test_V2_055_BB_04_same_path_does_not_schedule_cleanup():
    pre = SimpleNamespace(avatar=SimpleNamespace(path="/same.png"))
    obj, calls = _make_model(
        adding=False,
        pre_save=pre,
        new_vals={"avatar": SimpleNamespace(path="/same.png")},
    )
    assert obj.save() == "ok"
    assert calls["cleanup"] == []


def test_V2_055_BB_05_object_does_not_exist_falls_back_to_super_save():
    obj, calls = _make_model(adding=False, pre_save=ObjectDoesNotExist())
    assert obj.save() == "ok"
    assert calls["super_save"] == 1
    assert calls["cleanup"] == []
