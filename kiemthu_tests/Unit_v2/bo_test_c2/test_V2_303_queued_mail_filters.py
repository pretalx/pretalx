# V2-303 (queued_mail_filters) — Bộ test Hộp trắng (C2)
import pytest

from pretalx.mail.interfaces import filters as filters_module
from pretalx.mail.interfaces.filters import queued_mail_filters

pytestmark = pytest.mark.unit


def _stub_filters(monkeypatch):
    monkeypatch.setattr(
        filters_module,
        "SearchFilter",
        lambda **kwargs: ("search", kwargs),
    )
    monkeypatch.setattr(
        filters_module,
        "MailStatusFilter",
        lambda **kwargs: ("status", kwargs),
    )
    monkeypatch.setattr(
        filters_module,
        "MailTrackFilter",
        lambda **kwargs: ("track", kwargs),
    )


def test_V2_303_C2_branch_L60_true_not_sent(monkeypatch):
    """Phủ nhánh L60->L61 (Đúng): not context.get('sent') là True."""
    _stub_filters(monkeypatch)

    result = queued_mail_filters({"sent": False})

    assert [item[0] for item in result] == ["search", "status", "track"]
    assert result[0][1]["search"] is filters_module.search_mails
    assert result[1][1]["name"] == "status"
    assert result[1][1]["field"] == "computed_state"
    assert result[1][1]["with_counts"] is True
    assert result[2][1]["name"] == "track"
    assert result[2][1]["field"] == "submissions__track"
    assert result[2][1]["count_attr"] == "mail_count"
    assert result[2][1]["distinct"] is True


def test_V2_303_C2_branch_L60_false_sent_true(monkeypatch):
    """Phủ nhánh L60->L69 (Sai): context.get('sent') truthy."""
    _stub_filters(monkeypatch)

    result = queued_mail_filters({"sent": True})

    assert [item[0] for item in result] == ["search", "track"]
