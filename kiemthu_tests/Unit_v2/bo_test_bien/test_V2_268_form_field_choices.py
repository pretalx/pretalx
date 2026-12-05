"""V2-268 (form_field_choices) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `field` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-268 (form_field_choices) — Bộ test Biên & Cận biên
from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices


pytestmark = pytest.mark.unit


def test_V2_268_BB_06():
    assert form_field_choices(forms.ChoiceField(choices=[])) == {}


def test_V2_268_BB_07():
    assert form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) == {"k": "Val"}
