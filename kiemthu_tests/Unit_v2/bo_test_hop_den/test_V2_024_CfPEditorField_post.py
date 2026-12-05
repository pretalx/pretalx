"""V2-024 (CfPEditorField.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.POST (hợp lệ của CfPFieldConfigForm), self.field_key so với request.event.cfp.fields, Tập trường tùy chọn trong form.fields
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

def _make_view(field_key="title", step_id="info", field_label="Title"):
    flow_calls = []
    flow = SimpleNamespace(
        update_field_config=lambda sid, fkey, label, help_text: flow_calls.append(
            (sid, fkey, label, help_text)
        )
    )
    view = SimpleNamespace(
        field_key=field_key,
        step_id=step_id,
        field_label=field_label,
        flow=flow,
        flow_calls=flow_calls,
        get_step_context=lambda sid: {"step_id": sid, "ok": True},
    )
    return view

@pytest.fixture(autouse=True)
def _stub_atomic_and_render(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    monkeypatch.setattr(cfp_views, "serialize_i18n", lambda v: f"i18n:{v}")

    def _fake_render(request, template, ctx):
        resp = HttpResponse(template)
        resp.rendered_template = template
        resp.rendered_ctx = ctx
        return resp

    monkeypatch.setattr(cfp_views, "render", _fake_render)

def test_V2_024_BB_01_invalid_form_renders_modal(monkeypatch):
    fake_form = _FakeForm(valid=False)
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="title")

    resp = CfPEditorField.post(view, req)
    assert resp.rendered_template == "orga/cfp/editor.html#field-modal"
    assert resp.rendered_ctx["form"] is fake_form
    assert not cfp.saved

def test_V2_024_BB_02_valid_existing_field_no_limits(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True},
        cleaned_data={"visibility": "required", "label": "T", "help_text": "H"},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"title": {"visibility": "optional"}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="title")

    resp = CfPEditorField.post(view, req)
    assert cfp.fields["title"]["visibility"] == "required"
    assert cfp.saved is True
    assert view.flow_calls == [("info", "title", "i18n:T", "i18n:H")]
    assert resp.rendered_template == "orga/cfp/editor.html#step-content-inner"
    assert resp["HX-Trigger"] == "closeModal"

def test_V2_024_BB_03_valid_new_field_with_lengths(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "min_length": True, "max_length": True},
        cleaned_data={"visibility": "optional", "min_length": 10, "max_length": 500},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {"abstract": {"default": True}})
    cfp = _FakeCfP({})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="abstract")

    resp = CfPEditorField.post(view, req)
    assert cfp.fields["abstract"]["default"] is True
    assert cfp.fields["abstract"]["min_length"] == 10
    assert cfp.fields["abstract"]["max_length"] == 500
    assert cfp.saved is True
    assert resp["HX-Trigger"] == "closeModal"

def test_V2_024_BB_04_valid_with_max(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "max": True},
        cleaned_data={"visibility": "optional", "max": 5},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"tags": {}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="tags")

    CfPEditorField.post(view, req)
    assert cfp.fields["tags"]["max"] == 5
    assert cfp.saved is True

def test_V2_024_BB_05_valid_with_min_max_number(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "min_number": True, "max_number": True},
        cleaned_data={"visibility": "required", "min_number": 15, "max_number": 60},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"duration": {}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="duration")

    CfPEditorField.post(view, req)
    assert cfp.fields["duration"]["min"] == 15
    assert cfp.fields["duration"]["max"] == 60
    assert cfp.saved is True
