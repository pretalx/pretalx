# U120 (Event.clean) — Bộ test Hộp trắng (C2)
from datetime import date
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models import event as event_model_module
from pretalx.event.models.event import Event


pytestmark = pytest.mark.unit

def _make_event(*, slug="TestSlug", adding=True, date_from=None, date_to=None, locale="en", locales="en"):
    ev = Event(
        slug=slug,
        date_from=date_from,
        date_to=date_to,
        locale=locale,
        locales=locales,
    )
    ev._state = SimpleNamespace(adding=adding)
    return ev


def test_event_clean_normalises_slug_and_validates_uniqueness(monkeypatch):
    calls = []
    monkeypatch.setattr(
        event_model_module,
        "validate_event_slug_unique",
        lambda slug, exclude_event=None: calls.append((slug, exclude_event)),
    )

    ev_new = _make_event(
        slug="MyEvent",
        adding=True,
        date_from=date(2025, 5, 1),
        date_to=date(2025, 5, 2),
        locale="en",
        locales="en,de",
    )
    ev_new.clean()
    assert ev_new.slug == "myevent"
    assert calls[0] == ("myevent", None)

    ev_existing = _make_event(slug="", adding=False, date_from=None, date_to=None, locale="", locales="")
    ev_existing.clean()
    assert ev_existing.slug == ""
    assert calls[1] == ("", ev_existing)


def test_event_clean_rejects_date_from_after_date_to(monkeypatch):
    monkeypatch.setattr(
        event_model_module, "validate_event_slug_unique", lambda *a, **kw: None
    )
    ev = _make_event(
        date_from=date(2025, 5, 5),
        date_to=date(2025, 5, 1),
    )

    with pytest.raises(ValidationError) as exc_info:
        ev.clean()

    assert "date_from" in exc_info.value.message_dict


def test_event_clean_rejects_locale_not_in_locales(monkeypatch):
    monkeypatch.setattr(
        event_model_module, "validate_event_slug_unique", lambda *a, **kw: None
    )
    ev = _make_event(
        date_from=date(2025, 5, 1),
        date_to=date(2025, 5, 2),
        locale="fr",
        locales="en,de",
    )

    with pytest.raises(ValidationError) as exc_info:
        ev.clean()

    assert "locale" in exc_info.value.message_dict
