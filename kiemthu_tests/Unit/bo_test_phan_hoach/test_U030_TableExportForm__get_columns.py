# U030 (TableExportForm._get_columns) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('columns, expected', [(['state', 'title'], ['state', 'title']), ([''], []), (['indicator', 'title'], ['title']), (['code', 'title'], ['title']), (['not_exist', 'title'], ['title'])], ids=['U030-BB-01', 'U030-BB-02', 'U030-BB-09', 'U030-BB-10', 'U030-BB-11'])
def test_get_columns_bound(event, columns, expected):
    form = _form(event, data=_qd(columns=columns))
    assert form._get_columns() == expected


def test_U030_BB_03(event):
    TrackFactory(event=event)
    form = _form(event, instance=_saved(event, columns=["track", "title"]))
    assert form._get_columns() == ["track", "title"]


def test_U030_BB_04(event):
    instance = _saved(event)
    instance.columns = None
    form = _form(event, instance=instance)
    assert form._get_columns() == _default(form)


def test_U030_BB_05(event):
    user = _user(event)
    table = _live(event, user)
    for name in list(table.columns.names()):
        if name in ("title", "state", "actions"):
            table.columns.show(name)
        else:
            table.columns.hide(name)
    form = _form(event, user=user, table=table)
    assert form._get_columns() == ["title", "state"]


def test_U030_BB_06(event):
    user = _user(event)
    user.get_event_preferences(event).set(
        "tables.SubmissionTable.columns", ["state"], commit=True
    )
    form = _form(event, user=user)
    assert form._get_columns() == ["state"]


@pytest.mark.parametrize("user", ["orga", None], ids=["U030-BB-07", "U030-BB-08"])
def test_get_columns_default(event, user, mocker):
    # base_queryset (phụ thuộc quyền) không thuộc unit: mock để user=None dựng được bảng
    mocker.patch.object(
        SubmissionTable, "base_queryset", return_value=Submission.objects.none()
    )
    form = _form(event, user=user)
    assert form._get_columns() == _default(form)
