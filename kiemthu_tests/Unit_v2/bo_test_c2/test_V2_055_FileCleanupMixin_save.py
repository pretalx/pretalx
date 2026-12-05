# V2-055 (FileCleanupMixin.save) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from pretalx.common.models.mixins import FileCleanupMixin

pytestmark = pytest.mark.unit


def _build(file_fields, adding, pre_save, new_vals):
    cleanups = []

    class _Base:
        def save(self, *args, **kwargs):
            return "saved"

    class _Dummy(FileCleanupMixin, _Base):
        _file_fields = file_fields

        class objects:
            @staticmethod
            def get(pk):
                if isinstance(pre_save, Exception):
                    raise pre_save
                return pre_save

        def _schedule_file_cleanup(self, field, path):
            cleanups.append((field, path))

    obj = _Dummy()
    obj.pk = 10
    obj._state = SimpleNamespace(adding=adding)
    for k, v in new_vals.items():
        setattr(obj, k, v)
    return obj, cleanups


def test_c2_adding_early_return():
    # L223->L226 (True)
    obj, cleanups = _build(("f1",), True, SimpleNamespace(), {})
    assert obj.save() == "saved"
    assert cleanups == []


def test_c2_object_does_not_exist():
    # L223->L228 (False), L230->L231 (except)
    obj, cleanups = _build(("f1",), False, ObjectDoesNotExist(), {})
    assert obj.save() == "saved"
    assert cleanups == []


def test_c2_zero_file_fields_and_zero_old_files():
    # L223->L228 (False), L234->L240 (0 iter), L241->L243 (0 iter)
    obj, cleanups = _build((), False, SimpleNamespace(), {})
    assert obj.save() == "saved"
    assert cleanups == []


def test_c2_all_field_comparison_branches():
    # L234->L235 (loop), L235->L234 (old_value falsy), L235->L236 (old_value truthy),
    # L237->L234 (new_value falsy or same path), L237->L238 (different path),
    # L241->L242 (loop cleanup), L241->L243 (exit)
    pre = SimpleNamespace(
        empty_old=None,
        same_path=SimpleNamespace(path="/same"),
        cleared=SimpleNamespace(path="/gone"),
        changed=SimpleNamespace(path="/old"),
    )
    new_vals = {
        "empty_old": SimpleNamespace(path="/new"),
        "same_path": SimpleNamespace(path="/same"),
        "cleared": None,
        "changed": SimpleNamespace(path="/new"),
    }
    obj, cleanups = _build(("empty_old", "same_path", "cleared", "changed"), False, pre, new_vals)
    assert obj.save() == "saved"
    assert cleanups == [("changed", "/old")]
