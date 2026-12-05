# U011 (TableExportForm.__init__) — Bộ test Biên & Cận biên


import pytest


from django import forms


from django.http import QueryDict


from pretalx.common.forms.exports import TableExportForm


from pretalx.common.models.exports import TableExport


from pretalx.common.tables.export import TableSerializer, get_table_serializers


from pretalx.orga.tables.submission import SubmissionTable


from pretalx.submission.models import Submission


from tests.factories import EventFactory, TrackFactory


from tests.utils import make_orga_user


pytestmark = pytest.mark.django_db


SIX = ["title", "state", "created", "speaker_count", "invitation_count", "pending_state"]


@pytest.fixture
def event():
    return EventFactory()


@pytest.fixture
def event2():
    return EventFactory(locales=["en", "de"])


def _user(event):
    return make_orga_user(event)


def _form(event, user="orga", instance=None, **kwargs):
    if user == "orga":
        user = _user(event)
    return TableExportForm(
        event=event,
        user=user,
        table_class=SubmissionTable,
        instance=instance if instance is not None else TableExport(),
        **kwargs,
    )


def _saved(event, **kwargs):
    kwargs.setdefault("serializer", "csv")
    return TableExport.objects.create(
        event=event, name="E", table="SubmissionTable", **kwargs
    )


def _live(event, user):
    return SubmissionTable(data=Submission.objects.none(), event=event, user=user)


def _qd(**lists):
    data = QueryDict(mutable=True)
    for key, values in lists.items():
        data.setlist(key, values)
    return data


def _default(form):
    excluded = {"code", "pk", "actions", "indicator"}
    present = set(form.table.columns.names())
    return [
        c for c in form.table.default_export_columns if c in present and c not in excluded
    ]


def test_U011_BB_08(event):
    form = _form(event)
    assert not {"csv_locale", "json_locale", "xlsx_locale"} & set(form.fields)
    assert form.option_field_names == [
        ("xlsx", "xlsx_list_delimiter"),
        ("csv", "csv_delimiter"),
        ("csv", "csv_list_delimiter"),
    ]


def test_U011_BB_09(event2):
    form = _form(event2)
    assert {"csv_locale", "json_locale", "xlsx_locale"} <= set(form.fields)
    assert form.fields["json_locale"].initial == "__all__"
    assert form.fields["csv_locale"].initial == event2.locale
