"""V2-145 (JsonSubfieldMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): super().save (lớp cha trong MRO), kwargs["commit"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
