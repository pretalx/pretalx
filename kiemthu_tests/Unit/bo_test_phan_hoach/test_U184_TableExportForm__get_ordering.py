# U184 (TableExportForm._get_ordering) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('ordering, expected', [(['-title', 'state'], ['-title', 'state']), (['title', 'unknown', 'actions'], ['title']), (['title', '-title'], ['title']), (['title', ''], ['title'])], ids=['U184-BB-01', 'U184-BB-06', 'U184-BB-07', 'U184-BB-08'])
def test_get_ordering_bound(event, ordering, expected):
    form = _form(event, data=_qd(ordering=ordering))
    assert form._get_ordering() == expected


def test_U184_BB_02(event):
    instance = _saved(event, ordering=["-state"])
    form = _form(event, instance=instance, data=_qd(serializer=["csv"]))
    assert form._get_ordering() == ["-state"]


def test_U184_BB_03(event):
    instance = _saved(event)
    instance.ordering = None
    assert _form(event, instance=instance)._get_ordering() == []


def test_U184_BB_04(event):
    form = _form(event, initial={"ordering": ["title"]})
    assert form._get_ordering() == ["title"]


def test_U184_BB_05(event):
    assert _form(event, initial={})._get_ordering() == []
