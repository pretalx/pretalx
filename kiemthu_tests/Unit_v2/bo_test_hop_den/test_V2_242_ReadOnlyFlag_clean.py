"""V2-242 (ReadOnlyFlag.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.read_only
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django import forms

from pretalx.common.forms.mixins import ReadOnlyFlag

pytestmark = pytest.mark.unit

class _BaseForm:
    def __init__(self):
        self.fields = {}
        self.super_cleaned = False

    def clean(self):
        self.super_cleaned = True
        return {"name": "ok"}

class _DummyForm(ReadOnlyFlag, _BaseForm):
    pass

def test_V2_242_BB_01_read_only_raises_validation_error():
    form = _DummyForm(read_only=True)
    with pytest.raises(forms.ValidationError, match="You are trying to change read-only data."):
        form.clean()
    assert form.super_cleaned is False

def test_V2_242_BB_02_editable_delegates_to_super_clean():
    form = _DummyForm(read_only=False)
    assert form.clean() == {"name": "ok"}
    assert form.super_cleaned is True
