"""V2-145 (JsonSubfieldMixin.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `super().save` (lớp cha trong MRO), `kwargs["commit"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-145 (JsonSubfieldMixin.save) — Bộ test Phân hoạch
from unittest.mock import MagicMock
import pytest
from pretalx.common.forms.mixins import JsonSubfieldMixin

pytestmark = pytest.mark.unit


class _BaseWithSave:
    def __init__(self, instance):
        self._returned = instance
        self.super_calls = []

    def save(self, *args, **kwargs):
        self.super_calls.append((args, kwargs))
        return self._returned


class _FormWithSuperSave(JsonSubfieldMixin, _BaseWithSave):
    def __init__(self, instance):
        _BaseWithSave.__init__(self, instance)
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


class _FormWithoutSuperSave(JsonSubfieldMixin):
    def __init__(self, instance):
        self.instance = instance
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


def test_V2_145_BB_01_super_save_default_commit():
    inst = MagicMock()
    form = _FormWithSuperSave(inst)
    res = form.save("arg1", extra=1)
    assert res is inst
    assert form.super_calls == [(("arg1",), {"extra": 1})]
    assert form.applied == 1
    inst.save.assert_called_once_with()


def test_V2_145_BB_02_super_save_commit_false():
    inst = MagicMock()
    form = _FormWithSuperSave(inst)
    res = form.save(commit=False)
    assert res is inst
    assert form.super_calls == [((), {"commit": False})]
    assert form.applied == 1
    inst.save.assert_not_called()


def test_V2_145_BB_03_no_super_save_commit_true():
    inst = MagicMock()
    form = _FormWithoutSuperSave(inst)
    res = form.save(commit=True)
    assert res is inst
    assert form.applied == 1
    inst.save.assert_called_once_with()


def test_V2_145_BB_04_no_super_save_commit_false():
    inst = MagicMock()
    form = _FormWithoutSuperSave(inst)
    res = form.save(commit=False)
    assert res is inst
    assert form.applied == 1
    inst.save.assert_not_called()
