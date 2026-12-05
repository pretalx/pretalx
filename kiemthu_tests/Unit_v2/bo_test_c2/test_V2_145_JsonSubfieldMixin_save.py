# V2-145 (JsonSubfieldMixin.save) — Bộ test Hộp trắng (C2)
from unittest.mock import MagicMock
import pytest
from pretalx.common.forms.mixins import JsonSubfieldMixin

pytestmark = pytest.mark.unit


class _BaseWithSave:
    def __init__(self, inst):
        self._inst = inst
        self.calls = []

    def save(self, *args, **kwargs):
        self.calls.append((args, kwargs))
        return self._inst


class _WithSuper(JsonSubfieldMixin, _BaseWithSave):
    def __init__(self, inst):
        _BaseWithSave.__init__(self, inst)
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


class _WithoutSuper(JsonSubfieldMixin):
    def __init__(self, inst):
        self.instance = inst
        self.applied = 0

    def _apply_json_subfields(self):
        self.applied += 1


def test_c2_super_save_true_and_commit_true():
    # L83->L84 (Đúng), L92->L93 (Đúng)
    inst = MagicMock()
    form = _WithSuper(inst)
    assert form.save() is inst
    assert len(form.calls) == 1
    assert form.applied == 1
    inst.save.assert_called_once()


def test_c2_super_save_false_and_commit_false():
    # L83->L86 (Sai), L92->L94 (Sai)
    inst = MagicMock()
    form = _WithoutSuper(inst)
    assert form.save(commit=False) is inst
    assert form.applied == 1
    inst.save.assert_not_called()
