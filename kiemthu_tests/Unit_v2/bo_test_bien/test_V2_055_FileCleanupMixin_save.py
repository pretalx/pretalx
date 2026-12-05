"""V2-055 (FileCleanupMixin.save) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `kwargs["update_fields"]`, `pre_save_instance` (truy vấn DB) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-055 (FileCleanupMixin.save) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.models.mixins import FileCleanupMixin

pytestmark = pytest.mark.unit


def _make_model(file_fields, pre_save, new_vals):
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
    obj, cleanups = _make_model((), SimpleNamespace(), {})
    assert obj.save() == "ok"
    assert cleanups == []


def test_V2_055_BB_07_file_fields_len_1():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a")]


def test_V2_055_BB_08_file_fields_len_2():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a1"), f2=SimpleNamespace(path="/a2"))
    obj, cleanups = _make_model(
        ("f1", "f2"),
        pre,
        {"f1": SimpleNamespace(path="/b1"), "f2": SimpleNamespace(path="/b2")},
    )
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a1"), ("f2", "/a2")]


def test_V2_055_BB_09_empty_update_fields_still_checks():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save(update_fields=[]) == "ok"
    assert cleanups == [("f1", "/a")]
