# V2-171 (delivery_text) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.render import delivery_text

pytestmark = pytest.mark.unit


def test_c2_branch_no_event_or_empty_signature():
    # Phủ nhánh 1: L202->L203 (Đúng: event=None và signature="")
    assert delivery_text(SimpleNamespace(text="Body", event=None)) == "Body"
    assert (
        delivery_text(
            SimpleNamespace(text="Body", event=SimpleNamespace(mail_settings={"signature": ""}))
        )
        == "Body"
    )


def test_c2_branch_signature_without_prefix():
    # Phủ nhánh 2: L202->L204 (Sai) và nhánh 3: L205->L206 (not startswith("-- ") Đúng)
    mail = SimpleNamespace(
        text="Body",
        event=SimpleNamespace(mail_settings={"signature": "Organiser"}),
    )
    assert delivery_text(mail) == "Body\n-- \nOrganiser"


def test_c2_branch_signature_with_prefix():
    # Phủ nhánh 2: L202->L204 (Sai) và nhánh 4: L205->L207 (not startswith("-- ") Sai)
    mail = SimpleNamespace(
        text="Body",
        event=SimpleNamespace(mail_settings={"signature": "-- \nOrganiser"}),
    )
    assert delivery_text(mail) == "Body\n-- \nOrganiser"
