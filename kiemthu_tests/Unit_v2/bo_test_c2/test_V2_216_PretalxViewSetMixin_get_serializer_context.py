# V2-216 (PretalxViewSetMixin.get_serializer_context) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit


class _BaseView:
    def get_serializer_context(self):
        return {"request": "req"}


class _DummyViewSet(PretalxViewSetMixin, _BaseView):
    pass


def test_V2_216_C2_branch_L55_true_sets_override_locale():
    view = _DummyViewSet()
    view.api_version = "2026-01-01"
    view.event = SimpleNamespace(locales=["en", "vi"])
    view.request = SimpleNamespace(GET={"lang": "vi"})

    ctx = view.get_serializer_context()

    assert ctx == {
        "request": "req",
        "api_version": "2026-01-01",
        "override_locale": "vi",
    }


def test_V2_216_C2_branch_L55_false_skips_override_locale():
    view = _DummyViewSet()
    view.api_version = "2026-01-01"
    view.event = SimpleNamespace(locales=["en"])
    view.request = SimpleNamespace(GET={"lang": "ja"})

    ctx = view.get_serializer_context()

    assert ctx == {"request": "req", "api_version": "2026-01-01"}
    assert "override_locale" not in ctx
