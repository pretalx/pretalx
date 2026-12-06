"""V2-063 (CfPForm.clean_count_length_in) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Giới hạn max_length cấu hình, Giới hạn min_length cấu hình, Số trường trong self.instance.fields
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Đơn vị đếm độ dài (count_length_in), Tên khóa trường cấu hình (field_key), Giới hạn DB của trường (model_field.max_length)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_form_bva(fields):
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
    form = _make_form_bva({"title": {"max_length": 199}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_09_max_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"max_length": 200}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_10_max_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"max_length": 201}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)

def test_v2_063_bb_11_min_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 200, "max_length": None}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_12_min_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 201, "max_length": None}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)


def test_v2_063_bb_13_min_length_minus_one(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 199, "max_length": None}})
    assert CfPForm.clean_count_length_in(form) == "chars"
