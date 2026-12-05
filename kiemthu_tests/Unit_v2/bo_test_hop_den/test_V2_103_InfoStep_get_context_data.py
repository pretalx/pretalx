"""V2-103 (InfoStep.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.resource_formset
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._get_stored_resource_files(), self._resources_enabled
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _StubInfoStep(InfoStep):
    resource_formset = None
    _resources_enabled = False
    _stored = {}

    def _get_stored_resource_files(self):
        return self._stored

def _make_form(prefix):
    widget = SimpleNamespace(stored_filename="unset")
    return SimpleNamespace(
        prefix=prefix,
        fields={"resource": SimpleNamespace(widget=widget)},
    )

def _make_step(monkeypatch, *, formset=None, stored=None, enabled=False, base_ctx=None):
    monkeypatch.setattr(
        FormFlowStep,
        "get_context_data",
        lambda self, **kw: {**(base_ctx or {}), **kw},
    )
    step = object.__new__(_StubInfoStep)
    step.resource_formset = formset
    step._resources_enabled = enabled
    step._stored = stored if stored is not None else {}
    return step

def test_V2_103_BB_01_no_formset_and_resources_disabled(monkeypatch):
    step = _make_step(monkeypatch, formset=None, enabled=False, base_ctx={"base": 1})
    result = step.get_context_data(extra="x")
    assert result == {
        "base": 1,
        "extra": "x",
        "resource_formset": None,
        "resources_enabled": False,
    }
    assert "force_multipart" not in result

def test_V2_103_BB_02_no_formset_and_resources_enabled(monkeypatch):
    step = _make_step(monkeypatch, formset=None, enabled=True)
    result = step.get_context_data()
    assert result["resource_formset"] is None
    assert result["resources_enabled"] is True
    assert result["force_multipart"] is True

def test_V2_103_BB_03_formset_with_matching_stored_file(monkeypatch):
    form = _make_form("resource-0")
    formset = SimpleNamespace(forms=[form])
    step = _make_step(
        monkeypatch,
        formset=formset,
        stored={"resource-0-resource": SimpleNamespace(name="slides.pdf")},
        enabled=True,
    )
    result = step.get_context_data()
    assert form.fields["resource"].widget.stored_filename == "slides.pdf"
    assert result["resource_formset"] is formset
    assert result["force_multipart"] is True

def test_V2_103_BB_04_formset_without_matching_stored_file(monkeypatch):
    form = _make_form("resource-0")
    formset = SimpleNamespace(forms=[form])
    step = _make_step(monkeypatch, formset=formset, stored={}, enabled=False)
    result = step.get_context_data()
    assert form.fields["resource"].widget.stored_filename is None
    assert "force_multipart" not in result

def test_V2_103_BB_05_formset_with_empty_forms(monkeypatch):
    formset = SimpleNamespace(forms=[])
    step = _make_step(monkeypatch, formset=formset, stored={}, enabled=True)
    result = step.get_context_data()
    assert result["resource_formset"] is formset
    assert result["force_multipart"] is True

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_form_bva(prefix):
    return SimpleNamespace(
        prefix=prefix,
        fields={"resource": SimpleNamespace(widget=SimpleNamespace(stored_filename="unset"))},
    )

def _make_step_bva(monkeypatch, formset, stored):
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = formset
    step._resources_enabled = False
    step._stored = stored
    return step

def test_V2_103_BVA_01_zero_forms(monkeypatch):
    formset = SimpleNamespace(forms=[])
    step = _make_step_bva(monkeypatch, formset, {})
    result = step.get_context_data()
    assert result["resource_formset"] is formset

def test_V2_103_BVA_02_one_form(monkeypatch):
    f0 = _make_form_bva("r-0")
    formset = SimpleNamespace(forms=[f0])
    step = _make_step_bva(monkeypatch, formset, {"r-0-resource": SimpleNamespace(name="a.pdf")})
    step.get_context_data()
    assert f0.fields["resource"].widget.stored_filename == "a.pdf"

def test_V2_103_BVA_03_two_forms(monkeypatch):
    f0, f1 = _make_form_bva("r-0"), _make_form_bva("r-1")
    formset = SimpleNamespace(forms=[f0, f1])
    step = _make_step_bva(monkeypatch, formset, {"r-0-resource": SimpleNamespace(name="a.pdf")})
    step.get_context_data()
    assert f0.fields["resource"].widget.stored_filename == "a.pdf"
    assert f1.fields["resource"].widget.stored_filename is None
