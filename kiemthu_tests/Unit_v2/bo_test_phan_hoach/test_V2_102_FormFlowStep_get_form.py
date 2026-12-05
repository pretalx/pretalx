"""V2-102 (FormFlowStep.get_form) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.get_files()` (`stored_files`), `from_storage`, `self.request.method`, `self.get_form_data()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-102 (FormFlowStep.get_form) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep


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
