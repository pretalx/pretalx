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
        lambda self, **kw: {},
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
        urls=SimpleNamespace(delete="/del/", copy="/copy/"),
    )
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            orga_urls=SimpleNamespace(compose_mails_sessions="/compose/")
        )
    )
    return view


def test_V2_086_C2_history_true_edit_no_error(monkeypatch):
    # Nhánh L352→L353 (Đúng), L354→L355 (Đúng), has_error=False
    view = _make_view(monkeypatch, history_log_entries=[1], permission_action="edit", has_error=False)
    ctx = view.get_context_data()
    assert "tablist" in ctx
    assert str(ctx["submit_buttons"][1].label) == "Save and send"


def test_V2_086_C2_history_false_edit_has_error(monkeypatch):
    # Nhánh L352→L354 (Sai), L354→L355 (Đúng), has_error=True
    view = _make_view(monkeypatch, history_log_entries=[], permission_action="edit", has_error=True)
    ctx = view.get_context_data()
    assert "tablist" not in ctx
    assert str(ctx["submit_buttons"][1].label) == "Save and retry"


def test_V2_086_C2_non_edit_sent_with_template(monkeypatch):
    # Nhánh L354→L369 (Sai), L369→L370 (Đúng), L370→L371 (Đúng)
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=7,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/compose/?template=7"
    assert ctx["copy_to_draft_method"] == "get"


def test_V2_086_C2_non_edit_sent_without_template(monkeypatch):
    # Nhánh L354→L369 (Sai), L369→L370 (Đúng), L370→L376 (Sai)
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.SENT,
        template_id=None,
    )
    ctx = view.get_context_data()
    assert ctx["copy_to_draft_url"] == "/copy/"
    assert ctx["copy_to_draft_method"] == "post"


def test_V2_086_C2_non_edit_draft(monkeypatch):
    # Nhánh L354→L369 (Sai), L369→L378 (Sai)
    view = _make_view(
        monkeypatch,
        permission_action="view",
        state=QueuedMailStates.DRAFT,
    )
    ctx = view.get_context_data()
    assert "copy_to_draft_url" not in ctx
    assert "submit_buttons" not in ctx
