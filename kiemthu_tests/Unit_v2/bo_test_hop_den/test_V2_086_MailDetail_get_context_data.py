"""V2-086 (MailDetail.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.history_log_entries, self.permission_action, self.object.has_error (khi edit), self.object.state (khi không edit), self.object.template_id (khi không edit & state != DRAFT)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.mail.enums import QueuedMailStates

from pretalx.orga.views.mails import MailDetail

def _make_view(
    monkeypatch,
    history_log_entries=(),
    permission_action="edit",
    has_error=False,
    state=QueuedMailStates.DRAFT,
    template_id=None,
):
    monkeypatch.setattr(
        MailDetail.__bases__[0],
        "get_context_data",
        lambda self, **kw: {"base": True, **kw},
        raising=False,
    )
    view = MailDetail.__new__(MailDetail)
    view.history_log_entries = list(history_log_entries)
    view.history_tablist = {"history": "History"}
    view.permission_action = permission_action
    view.object = SimpleNamespace(
        has_error=has_error,
        state=state,
        template_id=template_id,
        urls=SimpleNamespace(delete="/orga/mail/1/delete/", copy="/orga/mail/1/copy/"),
    )
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            orga_urls=SimpleNamespace(compose_mails_sessions="/orga/compose/")
        )
    )
    return view

def test_V2_086_BB_01_edit_with_history_and_no_error(monkeypatch):
    view = _make_view(
        monkeypatch,
        history_log_entries=["log1"],
        permission_action="edit",
        has_error=False,
    )
    ctx = view.get_context_data()
    assert list(ctx["tablist"].keys()) == ["email", "history"]
    assert str(ctx["tablist"]["email"]) == "Email"
    assert len(ctx["submit_buttons"]) == 2
    assert str(ctx["submit_buttons"][1].label) == "Save and send"
    assert len(ctx["submit_buttons_extra"]) == 2

def test_V2_086_BB_02_edit_without_history_and_has_error(monkeypatch):
    view = _make_view(
        monkeypatch,
        history_log_entries=[],
        permission_action="edit",
        has_error=True,
    )
    ctx = view.get_context_data()
    assert "tablist" not in ctx
    assert str(ctx["submit_buttons"][1].label) == "Save and retry"
    assert len(ctx["submit_buttons_extra"]) == 2

def test_V2_086_BB_03_view_sent_with_template_id(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=42,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/orga/compose/?template=42"
    assert ctx["copy_to_draft_method"] == "get"

def test_V2_086_BB_04_view_sent_without_template_id(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=None,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/orga/mail/1/copy/"
    assert ctx["copy_to_draft_method"] == "post"

def test_V2_086_BB_05_view_draft_sets_no_action_buttons(monkeypatch):
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.DRAFT,
    )
    ctx = view.get_context_data()
    assert "submit_buttons" not in ctx
    assert "copy_to_draft_url" not in ctx
