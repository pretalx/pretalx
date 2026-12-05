"""V2-046 (InfoStep.get_resource_formset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self._get_stored_resource_files(), self.cfp_session["data"]["info__resources"]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._resources_enabled, submission, from_storage, self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def _make_step(
    enabled=True,
    method="GET",
    post_data=None,
    files=None,
    stored_files=None,
    cfp_session=None,
    get_files_val=None,
):
    req = SimpleNamespace(
        method=method,
        POST=post_data or {},
        FILES=dict(files or {}),
    )
    return SimpleNamespace(
        _resources_enabled=enabled,
        request=req,
        _get_stored_resource_files=lambda: dict(stored_files or {}),
        cfp_session=cfp_session or {},
        get_files=lambda: get_files_val if get_files_val is not None else {},
    )

def test_V2_046_BB_01_resources_disabled_returns_none(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(enabled=False)
    assert InfoStep.get_resource_formset(step, submission=None) is None

def test_V2_046_BB_02_post_merges_new_stored_file(monkeypatch):
    _patch_formset_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = _make_step(
        enabled=True,
        method="POST",
        post_data={"a": "1"},
        files={"f1": "new1"},
        stored_files={"f2": "old2"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=False)
    assert fs.data == {"a": "1"}
    assert fs.files == {"f1": "new1", "f2": "old2"}
    assert fs.queryset is sub_qs
    assert fs.prefix == "resource"

def test_V2_046_BB_03_post_keeps_uploaded_file_over_stored(monkeypatch):
    none_qs = _patch_formset_deps(monkeypatch)
    step = _make_step(
        enabled=True,
        method="POST",
        post_data={"a": "1"},
        files={"f1": "new1"},
        stored_files={"f1": "old1"},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "new1"}
    assert fs.queryset is none_qs

def test_V2_046_BB_04_post_from_storage_uses_cfp_session(monkeypatch):
    _patch_formset_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = _make_step(
        enabled=True,
        method="POST",
        cfp_session={"data": {"info__resources": {"k": "v"}}},
        get_files_val={"sf": "stored_f"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=True)
    assert fs.data["k"] == "v"
    assert fs.files == {"sf": "stored_f"}
    assert fs.queryset is sub_qs
    assert fs.prefix == "resource"

def test_V2_046_BB_05_get_without_stored_returns_empty_formset(monkeypatch):
    none_qs = _patch_formset_deps(monkeypatch)
    step = _make_step(enabled=True, method="GET", cfp_session={})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert not hasattr(fs, "data")
    assert not hasattr(fs, "files")
    assert fs.queryset is none_qs
    assert fs.prefix == "resource"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_step_bva(method="POST", files=None, stored_files=None, cfp_session=None):
    return SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method=method, POST={}, FILES=dict(files or {})),
        _get_stored_resource_files=lambda: dict(stored_files or {}),
        cfp_session=cfp_session or {},
        get_files=lambda: {},
    )

def test_V2_046_BB_06_stored_files_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={"a": "v1"}, stored_files={})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"a": "v1"}

def test_V2_046_BB_07_stored_files_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={}, stored_files={"f1": "v1"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1"}

def test_V2_046_BB_08_stored_files_two(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={}, stored_files={"f1": "v1", "f2": "v2"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1", "f2": "v2"}

def test_V2_046_BB_09_session_stored_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="GET", cfp_session={"data": {"info__resources": {}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert not hasattr(fs, "data")

def test_V2_046_BB_10_session_stored_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="GET", cfp_session={"data": {"info__resources": {"r": "1"}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.data["r"] == "1"
