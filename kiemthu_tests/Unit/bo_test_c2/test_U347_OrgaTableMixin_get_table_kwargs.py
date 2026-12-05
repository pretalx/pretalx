# U347 (OrgaTableMixin.get_table_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


@pytest.mark.parametrize(
    ("filterset", "expect_filterset"),
    (
        ("FS", True),
        (None, False),
    ),
)
def test_orga_table_mixin_get_table_kwargs(monkeypatch, filterset, expect_filterset):
    from django_tables2.views import SingleTableMixin

    monkeypatch.setattr(
        SingleTableMixin, "get_table_kwargs", lambda self: {"existing": 1}
    )

    view = OrgaTableMixin()
    view.request = SimpleNamespace(event="EVT", user="USR")
    if filterset is not None:
        view.filterset = filterset

    kwargs = view.get_table_kwargs()

    assert kwargs["existing"] == 1
    assert kwargs["event"] == "EVT"
    assert kwargs["user"] == "USR"
    if expect_filterset:
        assert kwargs["filterset"] == "FS"
    else:
        assert "filterset" not in kwargs
