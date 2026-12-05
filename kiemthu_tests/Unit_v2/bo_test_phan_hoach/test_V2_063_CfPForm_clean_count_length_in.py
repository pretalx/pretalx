"""V2-063 (CfPForm.clean_count_length_in) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.instance.fields (key & config), self.cleaned_data["count_length_in"] (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-063 (CfPForm.clean_count_length_in) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

pytestmark = pytest.mark.unit


def _make_form(count_length_in, fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": count_length_in},
        instance=SimpleNamespace(fields=fields),
    )


def test_v2_063_bb_01_words_skips_validation():
    form = _make_form("words", {"title": {"max_length": 500}})
    assert CfPForm.clean_count_length_in(form) == "words"


def test_v2_063_bb_02_chars_empty_fields():
    form = _make_form("chars", {})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_03_chars_non_configurable_field_skipped():
    form = _make_form("chars", {"unknown_field": {"max_length": 9999}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_04_chars_model_field_without_max_length_skipped(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=None, verbose_name="Abstract"),
    )
    form = _make_form("chars", {"abstract": {"max_length": 5000}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_05_chars_length_within_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 10, "max_length": 150}})
    assert CfPForm.clean_count_length_in(form) == "chars"


def test_v2_063_bb_06_chars_max_length_exceeds_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 10, "max_length": 250}})
    with pytest.raises(forms.ValidationError) as exc:
        CfPForm.clean_count_length_in(form)
    msg = str(exc.value)
    assert "250" in msg and "200" in msg


def test_v2_063_bb_07_chars_min_length_exceeds_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 220, "max_length": None}})
    with pytest.raises(forms.ValidationError) as exc:
        CfPForm.clean_count_length_in(form)
    msg = str(exc.value)
    assert "220" in msg and "200" in msg
