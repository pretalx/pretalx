"""V2-055 (FileCleanupMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): kwargs["update_fields"], pre_save_instance (truy vấn DB), `pre_save_instance` (truy vấn DB)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._state.adding
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from pretalx.common.models.mixins import FileCleanupMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_model_bva(file_fields, pre_save, new_vals):
    cleanups = []

    class _Base:
        def save(self, *args, **kwargs):
            return "ok"

    class _Dummy(FileCleanupMixin, _Base):
        _file_fields = file_fields
        objects = SimpleNamespace(get=lambda pk: pre_save)

        def _schedule_file_cleanup(self, field, path):
            cleanups.append((field, path))

    obj = _Dummy()
    obj.pk = 1
    obj._state = SimpleNamespace(adding=False)
    for k, v in new_vals.items():
        setattr(obj, k, v)
    return obj, cleanups

def test_V2_055_BB_06_file_fields_len_0():
    obj, cleanups = _make_model_bva((), SimpleNamespace(), {})
    assert obj.save() == "ok"
    assert cleanups == []

def test_V2_055_BB_07_file_fields_len_1():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a")]

def test_V2_055_BB_08_file_fields_len_2():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a1"), f2=SimpleNamespace(path="/a2"))
    obj, cleanups = _make_model_bva(
        ("f1", "f2"),
        pre,
        {"f1": SimpleNamespace(path="/b1"), "f2": SimpleNamespace(path="/b2")},
    )
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a1"), ("f2", "/a2")]

def test_V2_055_BB_09_empty_update_fields_still_checks():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save(update_fields=[]) == "ok"
    assert cleanups == [("f1", "/a")]


def test_V2_055_BB_10_update_fields_len_1_checks():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save(update_fields=["f1"]) == "ok"
    assert cleanups == [("f1", "/a")]
