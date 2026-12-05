# V2-102 (FormFlowStep.get_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep


pytestmark = pytest.mark.unit


def _build_step(method, files, stored_files, form_data, cleared=()):
    calls = {"form_kwargs": None, "annotated": []}

    def form_class(**kwargs):
        calls["form_kwargs"] = kwargs
        return SimpleNamespace(kwargs=kwargs)

    step = SimpleNamespace(
        request=SimpleNamespace(method=method, POST={"a": "1"}, FILES=dict(files)),
        form_class=form_class,
        get_files=lambda: stored_files,
        get_form_data=lambda: form_data,
        get_form_initial=lambda: {"init": True},
        get_form_kwargs=lambda: {"kw": 1},
        _is_cleared=lambda k: k in cleared,
        _annotate_stored_filenames=lambda form, sf: calls["annotated"].append((form, sf)),
    )
    return step, calls


def test_c2_branch_get_and_from_storage_true():
    # Phủ L159→L160 (Đúng) với cả data=None và data có giá trị
    step1, calls1 = _build_step("GET", {}, {"f": "v"}, None)
    form1 = FormFlowStep.get_form(step1, from_storage=False)
    assert calls1["form_kwargs"] == {
        "data": None,
        "initial": {"init": True},
        "files": None,
        "kw": 1,
    }
    assert calls1["annotated"] == [(form1, {"f": "v"})]

    step2, calls2 = _build_step("POST", {}, {"f": "v"}, {"a": "2"})
    form2 = FormFlowStep.get_form(step2, from_storage=True)
    assert calls2["form_kwargs"] == {
        "data": {"a": "2"},
        "initial": {},
        "files": {"f": "v"},
        "kw": 1,
    }
    assert calls2["annotated"] == [(form2, {"f": "v"})]


def test_c2_branch_post_loop_zero_iterations():
    # Phủ L159→L170 (Sai) và L171→L174 (thoát vòng lặp 0 lần)
    step, calls = _build_step("POST", {"existing": "e"}, None, None)
    form = FormFlowStep.get_form(step, from_storage=False)
    assert calls["form_kwargs"]["files"] == {"existing": "e"}
    assert calls["annotated"] == [(form, None)]


def test_c2_branch_post_loop_true_and_false_conditions():
    # Phủ L171→L172 (lặp nhiều lần), L172→L173 (Đúng), L172→L171 (Sai: trùng key và cleared)
    step, calls = _build_step(
        "POST",
        files={"dup": "new"},
        stored_files={"keep": "stored_keep", "dup": "old", "clr": "stored_clr"},
        form_data=None,
        cleared={"clr"},
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert calls["form_kwargs"]["files"] == {"dup": "new", "keep": "stored_keep"}
