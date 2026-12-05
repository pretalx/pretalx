"""V2-102 (FormFlowStep.get_form) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.get_files()` (`stored_files`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-102 (FormFlowStep.get_form) — Bộ test Hộp đen: Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep


pytestmark = pytest.mark.unit


def _make_post_step(stored_files):
    captured = {}

    def fake_form_class(**kwargs):
        captured["kwargs"] = kwargs
        return SimpleNamespace(**kwargs)

    step = SimpleNamespace(
        request=SimpleNamespace(method="POST", POST={"k": "v"}, FILES={}),
        form_class=fake_form_class,
        get_files=lambda: stored_files,
        get_form_data=lambda: None,
        get_form_initial=lambda: {},
        get_form_kwargs=lambda: {},
        _is_cleared=lambda key: False,
        _annotate_stored_filenames=lambda form, sf: None,
    )
    return step, captured


def test_V2_102_BVA_01_zero_stored_files():
    step, captured = _make_post_step({})
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {}


def test_V2_102_BVA_02_one_stored_file():
    f1 = object()
    step, captured = _make_post_step({"f1": f1})
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {"f1": f1}


def test_V2_102_BVA_03_two_stored_files():
    f1, f2 = object(), object()
    step, captured = _make_post_step({"f1": f1, "f2": f2})
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {"f1": f1, "f2": f2}
