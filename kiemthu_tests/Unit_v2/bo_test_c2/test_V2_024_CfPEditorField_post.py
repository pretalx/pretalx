# V2-024 (CfPEditorField.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db import transaction
from django.http import HttpResponse

from pretalx.orga.views import cfp as cfp_views
from pretalx.orga.views.cfp import CfPEditorField

pytestmark = pytest.mark.unit


class _FakeForm:
    def __init__(self, valid=True, fields=None, cleaned_data=None):
        self._valid = valid
        self.fields = fields if fields is not None else {}
        self.cleaned_data = cleaned_data if cleaned_data is not None else {}

    def is_valid(self):
        return self._valid


class _FakeCfP:
    def __init__(self, fields=None):
        self.fields = dict(fields) if fields is not None else {}
        self.saved = False

    def save(self):
        self.saved = True


def _make_view(field_key="title"):
    flow = SimpleNamespace(update_field_config=lambda *a: None)
    return SimpleNamespace(
        field_key=field_key,
        step_id="step1",
        field_label="Title",
        flow=flow,
        get_step_context=lambda sid: {"step_id": sid},
    )


@pytest.fixture(autouse=True)
def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    monkeypatch.setattr(cfp_views, "serialize_i18n", lambda v: v)

    def _fake_render(request, template, ctx):
        resp = HttpResponse(template)
        resp.rendered_template = template
        return resp

    monkeypatch.setattr(cfp_views, "render", _fake_render)


def test_c2_L1307_true_invalid_form(monkeypatch):
    """Phủ nhánh: L1307->L1308 (Đúng)."""
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: _FakeForm(valid=False))
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=_FakeCfP()))
    resp = CfPEditorField.post(_make_view(), req)
    assert resp.rendered_template == "orga/cfp/editor.html#field-modal"


def test_c2_all_optional_branches_true(monkeypatch):
    """Phủ nhánh: L1307->L1316 (Sai), L1316->L1317 (Đúng), L1321->L1322 (Đúng),
    L1325->L1326 (Đúng), L1329->L1330 (Đúng), L1331->L1332 (Đúng), L1333->L1334 (Đúng)."""
    form = _FakeForm(
        valid=True,
        fields={
            "visibility": True,
            "min_length": True,
            "max_length": True,
            "max": True,
            "min_number": True,
            "max_number": True,
        },
        cleaned_data={
            "visibility": "required",
            "min_length": 5,
            "max_length": 100,
            "max": 3,
            "min_number": 1,
            "max_number": 10,
        },
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: form)
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {"custom": {"init": 1}})
    cfp = _FakeCfP({})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    resp = CfPEditorField.post(_make_view("custom"), req)
    assert cfp.fields["custom"] == {
        "init": 1,
        "visibility": "required",
        "min_length": 5,
        "max_length": 100,
        "min": 1,
        "max": 10,
    }
    assert cfp.saved is True
    assert resp["HX-Trigger"] == "closeModal"


def test_c2_all_optional_branches_false(monkeypatch):
    """Phủ nhánh: L1307->L1316 (Sai), L1316->L1319 (Sai), L1321->L1325 (Sai),
    L1325->L1329 (Sai), L1329->L1331 (Sai), L1331->L1333 (Sai), L1333->L1336 (Sai)."""
    form = _FakeForm(
        valid=True,
        fields={"visibility": True},
        cleaned_data={"visibility": "do_not_ask"},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: form)
    cfp = _FakeCfP({"title": {"visibility": "required"}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    resp = CfPEditorField.post(_make_view("title"), req)
    assert cfp.fields["title"] == {"visibility": "do_not_ask"}
    assert cfp.saved is True
    assert resp.rendered_template == "orga/cfp/editor.html#step-content-inner"
