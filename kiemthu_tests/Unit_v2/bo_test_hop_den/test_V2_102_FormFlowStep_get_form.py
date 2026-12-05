"""V2-102 (FormFlowStep.get_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.get_files() (stored_files), `self.get_files()` (`stored_files`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): from_storage, self.request.method, self.get_form_data()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_step(
    *,
    method="GET",
    post=None,
    files=None,
    stored_files=None,
    form_data=None,
    form_initial=None,
    form_kwargs=None,
    cleared_keys=(),
):
    captured = {}
    annotated = []

    def fake_form_class(**kwargs):
        captured["kwargs"] = kwargs
        form = SimpleNamespace(kwargs=kwargs)
        captured["form"] = form
        return form

    request = SimpleNamespace(
        method=method,
        POST=post if post is not None else {},
        FILES=files if files is not None else {},
    )
    step = SimpleNamespace(
        request=request,
        form_class=fake_form_class,
        get_files=lambda: stored_files,
        get_form_data=lambda: form_data,
        get_form_initial=lambda: form_initial if form_initial is not None else {},
        get_form_kwargs=lambda: form_kwargs if form_kwargs is not None else {"extra": 1},
        _is_cleared=lambda key: key in cleared_keys,
        _annotate_stored_filenames=lambda form, sf: annotated.append((form, sf)),
    )
    return step, captured, annotated

def test_V2_102_BB_01_get_without_stored_data():
    f1 = object()
    step, captured, annotated = _make_step(
        method="GET",
        stored_files={"f1": f1},
        form_data={},
        form_initial={"title": "Init"},
    )
    form = FormFlowStep.get_form(step, from_storage=False)
    assert form is captured["form"]
    assert captured["kwargs"] == {
        "data": None,
        "initial": {"title": "Init"},
        "files": None,
        "extra": 1,
    }
    assert annotated == [(form, {"f1": f1})]

def test_V2_102_BB_02_get_with_stored_data():
    f1 = object()
    step, captured, annotated = _make_step(
        method="GET",
        stored_files={"f1": f1},
        form_data={"title": "Saved"},
        form_initial={"title": "Init"},
    )
    form = FormFlowStep.get_form(step, from_storage=False)
    assert form is captured["form"]
    assert captured["kwargs"] == {
        "data": {"title": "Saved"},
        "initial": {},
        "files": {"f1": f1},
        "extra": 1,
    }
    assert annotated == [(form, {"f1": f1})]

def test_V2_102_BB_03_post_with_from_storage_true():
    f1 = object()
    step, captured, _ = _make_step(
        method="POST",
        post={"title": "PostVal"},
        stored_files={"f1": f1},
        form_data={"title": "Stored"},
    )
    FormFlowStep.get_form(step, from_storage=True)
    assert captured["kwargs"]["data"] == {"title": "Stored"}
    assert captured["kwargs"]["initial"] == {}
    assert captured["kwargs"]["files"] == {"f1": f1}

def test_V2_102_BB_04_post_merges_stored_file_without_mutating_request_files():
    f1 = object()
    req_files = {}
    step, captured, _ = _make_step(
        method="POST",
        post={"title": "PostVal"},
        files=req_files,
        stored_files={"f1": f1},
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["data"] == {"title": "PostVal"}
    assert captured["kwargs"]["files"] == {"f1": f1}
    assert req_files == {}

def test_V2_102_BB_05_post_does_not_override_uploaded_file():
    old_file = object()
    new_file = object()
    step, captured, _ = _make_step(
        method="POST",
        files={"f1": new_file},
        stored_files={"f1": old_file},
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {"f1": new_file}

def test_V2_102_BB_06_post_skips_cleared_stored_file():
    old_file = object()
    step, captured, _ = _make_step(
        method="POST",
        files={},
        stored_files={"f1": old_file},
        cleared_keys={"f1"},
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {}

def test_V2_102_BB_07_post_with_none_stored_files():
    f2 = object()
    step, captured, _ = _make_step(
        method="POST",
        files={"f2": f2},
        stored_files=None,
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert captured["kwargs"]["files"] == {"f2": f2}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
