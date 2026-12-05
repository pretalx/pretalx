# U277 (OrgaTableMixin.get_queryset) — Bộ test Hộp trắng (C2)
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


def test_orga_table_mixin_get_queryset_uses_custom_table_base_queryset():
    class CustomTable(PretalxTable):
        @classmethod
        def base_queryset(cls, event, user):
            return ("custom-qs", event, user)

    class Base:
        def get_queryset(self):
            return "super-qs"

    class View(OrgaTableMixin, Base):
        table_class = CustomTable
        request = SimpleNamespace(event="EVT", user="USR")

    assert View().get_queryset() == ("custom-qs", "EVT", "USR")


def test_orga_table_mixin_get_queryset_falls_back_to_super():
    class DefaultTable(PretalxTable):
        pass

    class Base:
        def get_queryset(self):
            return "super-qs"

    class ViewWithDefault(OrgaTableMixin, Base):
        table_class = DefaultTable

    class ViewWithoutTable(OrgaTableMixin, Base):
        table_class = None

    assert ViewWithDefault().get_queryset() == "super-qs"
    assert ViewWithoutTable().get_queryset() == "super-qs"
