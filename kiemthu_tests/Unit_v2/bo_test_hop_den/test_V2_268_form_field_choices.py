"""V2-268 (form_field_choices) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): field
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_268_BB_01():
    field = forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")])
    assert form_field_choices(field) == {"a": "Alpha", "b": "Beta"}

def test_V2_268_BB_02():
    field = forms.MultipleChoiceField(choices=[("x", "X")])
    assert form_field_choices(field) == {"x": "X"}

def test_V2_268_BB_03():
    field = forms.ModelChoiceField(queryset=None)
    assert form_field_choices(field) == {}

def test_V2_268_BB_04():
    assert form_field_choices(forms.CharField()) == {}

def test_V2_268_BB_05():
    assert form_field_choices(None) == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_268_BB_06():
    assert form_field_choices(forms.ChoiceField(choices=[])) == {}

def test_V2_268_BB_07():
    assert form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) == {"k": "Val"}
