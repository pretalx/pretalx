"""V2-063 (CfPForm.clean_count_length_in) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: self.instance.fields (key & config) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-063 (CfPForm.clean_count_length_in) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

pytestmark = pytest.mark.unit


def _make_form(fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": "chars"},
        instance=SimpleNamespace(fields=fields),
    )


def _patch_title_200(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )


def test_v2_063_bb_08_max_length_minus_one(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form({"title": {"max_length": 199}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_09_max_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form({"title": {"max_length": 200}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_10_max_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form({"title": {"max_length": 201}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)


def test_v2_063_bb_11_min_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form({"title": {"min_length": 200, "max_length": None}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_12_min_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form({"title": {"min_length": 201, "max_length": None}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)
