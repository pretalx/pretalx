"""V2-046 (InfoStep.get_resource_formset) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self._get_stored_resource_files()`, `self.cfp_session["data"]["info__resources"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-046 (InfoStep.get_resource_formset) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep

pytestmark = pytest.mark.unit


def _patch_formset_deps(monkeypatch):
    none_qs = object()
    monkeypatch.setattr(
        steps_module,
        "Resource",
        SimpleNamespace(objects=SimpleNamespace(none=lambda: none_qs)),
    )
    monkeypatch.setattr(
        steps_module,
        "modelformset_factory",
        lambda *args, **kwargs: (lambda **kw: SimpleNamespace(**kw)),
    )
    return none_qs


def _make_step(method="POST", files=None, stored_files=None, cfp_session=None):
    return SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method=method, POST={}, FILES=dict(files or {})),
        _get_stored_resource_files=lambda: dict(stored_files or {}),
        cfp_session=cfp_session or {},
        get_files=lambda: {},
    )


def test_V2_046_BB_06_stored_files_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(method="POST", files={"a": "v1"}, stored_files={})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"a": "v1"}


def test_V2_046_BB_07_stored_files_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(method="POST", files={}, stored_files={"f1": "v1"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1"}


def test_V2_046_BB_08_stored_files_two(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(method="POST", files={}, stored_files={"f1": "v1", "f2": "v2"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1", "f2": "v2"}


def test_V2_046_BB_09_session_stored_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(method="GET", cfp_session={"data": {"info__resources": {}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert not hasattr(fs, "data")


def test_V2_046_BB_10_session_stored_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(method="GET", cfp_session={"data": {"info__resources": {"r": "1"}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.data["r"] == "1"
