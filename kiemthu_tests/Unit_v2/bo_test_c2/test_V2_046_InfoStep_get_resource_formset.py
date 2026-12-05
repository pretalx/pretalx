# V2-046 (InfoStep.get_resource_formset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep

pytestmark = pytest.mark.unit


def _patch_deps(monkeypatch):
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


def test_c2_disabled_returns_none(monkeypatch):
    # L107->L108 (True)
    _patch_deps(monkeypatch)
    step = SimpleNamespace(_resources_enabled=False)
    assert InfoStep.get_resource_formset(step, submission=None) is None


def test_c2_post_loop_0_items(monkeypatch):
    # L107->L109 (False), L113->L115 (True), L116->L119 (0 iter)
    none_qs = _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={"x": "1"}, FILES={"a": "u1"}),
        _get_stored_resource_files=lambda: {},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.queryset is none_qs
    assert fs.files == {"a": "u1"}


def test_c2_post_loop_both_key_present_and_absent(monkeypatch):
    # L107->L109 (False), L113->L115 (True), L116->L117 (2 iters), L117->L116 (False), L117->L118 (True), L116->L119 (exit)
    _patch_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={"x": "1"}, FILES={"dup": "new"}),
        _get_stored_resource_files=lambda: {"dup": "old", "missing": "restored"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=False)
    assert fs.queryset is sub_qs
    assert fs.files == {"dup": "new", "missing": "restored"}


def test_c2_non_post_with_stored_data(monkeypatch):
    # L107->L109 (False), L113->L125 (False), L126->L127 (True)
    _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={}, FILES={}),
        cfp_session={"data": {"info__resources": {"field": "val"}}},
        get_files=lambda: {"f": "fileobj"},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=True)
    assert fs.data["field"] == "val"
    assert fs.files == {"f": "fileobj"}
    assert fs.prefix == "resource"


def test_c2_non_post_without_stored_data(monkeypatch):
    # L107->L109 (False), L113->L125 (False), L126->L132 (False)
    none_qs = _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="GET", POST={}, FILES={}),
        cfp_session={},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.queryset is none_qs
    assert fs.prefix == "resource"
    assert not hasattr(fs, "data")
