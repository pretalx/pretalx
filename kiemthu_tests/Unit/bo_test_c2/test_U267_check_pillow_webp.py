# U267 (check_pillow_webp) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.checks import ERROR, INFO, WARNING
from pretalx.common import checks


pytestmark = pytest.mark.unit


def test_check_pillow_webp_warns_when_webp_unsupported(monkeypatch):
    monkeypatch.setattr("PIL.features.check", lambda name: False)

    messages = checks.check_pillow_webp(app_configs=None)

    assert len(messages) == 1
    assert messages[0].level == WARNING
    assert messages[0].id == "pretalx.W005"


def test_check_pillow_webp_ok_when_webp_supported(monkeypatch):
    monkeypatch.setattr("PIL.features.check", lambda name: name == "webp")

    assert checks.check_pillow_webp(app_configs=None) == []
