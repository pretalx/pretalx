"""V2-087 (ComposeMailBaseView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.form_class.base_fields & khóa khớp trong self.request.GET, `self.form_class.base_fields` & khóa khớp trong `self.request.GET`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): "template" trong self.request.GET & kết quả MailTemplate, get_send_mail_exceptions(self.request), `"template"` trong `self.request.GET` & kết quả `MailTemplate`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_view(monkeypatch, get_params=None, base_fields=None, template=None, errors=()):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )

    class FakeManager:
        def filter(self, pk=None):
            return SimpleNamespace(first=lambda: template)

    monkeypatch.setattr(mails_views.MailTemplate, "objects", FakeManager())
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))

    event = SimpleNamespace(slug="conf")
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event=event, GET=dict(get_params or {}))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields or {}))
    return view, event

def test_V2_087_BB_01_no_template_no_matching_get_no_errors(monkeypatch):
    view, event = _make_view(
        monkeypatch, get_params={}, base_fields={"subject": None}, errors=[]
    )
    kw = view.get_form_kwargs()
    assert kw["event"] is event
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

def test_V2_087_BB_02_template_found_and_get_overrides_with_errors(monkeypatch):
    tpl = SimpleNamespace(subject="Orig", text="Body", reply_to="r@x.com", bcc="b@x.com")
    view, _ = _make_view(
        monkeypatch,
        get_params={"template": "5", "subject": "Override"},
        base_fields={"subject": None, "text": None},
        template=tpl,
        errors=["smtp error"],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {
        "subject": "Override",
        "text": "Body",
        "reply_to": "r@x.com",
        "bcc": "b@x.com",
    }
    assert kw["may_skip_queue"] is False

def test_V2_087_BB_03_template_not_found(monkeypatch):
    view, _ = _make_view(
        monkeypatch,
        get_params={"template": "999"},
        base_fields={"subject": None},
        template=None,
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

def test_V2_087_BB_04_empty_base_fields_ignores_get_params(monkeypatch):
    view, _ = _make_view(
        monkeypatch,
        get_params={"subject": "Ignored"},
        base_fields={},
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_view_bva(monkeypatch, get_params, base_fields):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: [])
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields))
    return view

def test_V2_087_BB_05_boundary_zero_base_fields(monkeypatch):
    view = _make_view_bva(monkeypatch, get_params={"subject": "Hi"}, base_fields={})
    assert view.get_form_kwargs()["initial"] == {}

def test_V2_087_BB_06_near_boundary_one_base_field(monkeypatch):
    view = _make_view_bva(
        monkeypatch, get_params={"subject": "Hi"}, base_fields={"subject": None}
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}

def test_V2_087_BB_07_near_boundary_two_base_fields_partial_match(monkeypatch):
    view = _make_view_bva(
        monkeypatch,
        get_params={"subject": "Hi"},
        base_fields={"subject": None, "text": None},
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}
