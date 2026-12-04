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


# ---------- U011: TableExportForm.__init__ ----------


def test_U011_BB_01(event):
    form = _form(event, require_name=False, can_save=True)
    assert isinstance(form.fields["save"], forms.BooleanField)
    assert form.fields["save"].required is False
    assert form.fields["name"].required is True
    assert form.fields["serializer"].initial == "csv"
    assert form.fields["csv_delimiter"].initial == ","
    assert form.fields["csv_list_delimiter"].initial == "newline"
    assert form.fields["xlsx_list_delimiter"].initial == "newline"
    assert not [name for name in form.fields if name.endswith("_locale")]
    assert form.live_table is False
    assert form.fresh_config is True
    assert form.filterset is not None
    assert form.filterset.apply_initials is True


def test_U011_BB_02(event2):
    user = _user(event2)
    instance = _saved(
        event2,
        serializer="xlsx",
        serializer_options={"delimiter": ";"},
        filters={"state": ["accepted"]},
    )
    table = _live(event2, user)
    form = _form(
        event2,
        user=user,
        instance=instance,
        require_name=True,
        can_save=True,
        table=table,
        data={"serializer": "csv", "name": "X"},
    )
    assert "save" not in form.fields
    assert form.fields["name"].required is True
    assert form.fields["serializer"].initial == "xlsx"
    assert form.fields["csv_delimiter"].initial == ";"
    assert form.fields["csv_locale"].required is True
    assert form.live_table is True
    assert form.table is table
    assert form.from_list_url is False
    assert form.fresh_config is False
    assert form.filter_data is form.data
    assert form.filterset is not None
    assert form.filterset.apply_initials is False


def test_U011_BB_03(event2):
    form = _form(
        event2,
        require_name=False,
        can_save=False,
        data={"serializer": "xlsx", "filters": "?state=submitted"},
    )
    assert "save" not in form.fields
    assert form.fields["name"].required is False
    assert form.fields["csv_locale"].required is False
    assert form.fields["json_locale"].required is False
    assert form.fields["xlsx_locale"].required is True
    assert form.from_list_url is True
    assert form.filter_data == QueryDict("state=submitted")
    assert form.fresh_config is False
    assert form.filterset.apply_initials is True


def test_U011_BB_04(event):
    form = _form(event, can_save=True, data={"serializer": "csv", "save": "on"})
    assert form.fields["name"].required is True


def test_U011_BB_05(event):
    form = _form(event, can_save=True, data={"serializer": "csv", "name": ""})
    assert form.fields["name"].required is False
    assert form.from_list_url is False
    assert form.filter_data is form.data


def test_U011_BB_06(event, mocker):
    class TxtSerializer(TableSerializer):
        identifier = "txt"
        options = {"prefix": lambda event: forms.CharField(required=False)}

    serializers = {**get_table_serializers(event), "txt": TxtSerializer}
    mocker.patch(
        "pretalx.common.forms.exports.get_table_serializers", return_value=serializers
    )
    form = _form(event, instance=TableExport(serializer_options={"prefix": "abc"}))
    assert form.fields["txt_prefix"].initial == "abc"


def test_U011_BB_07(event):
    form = _form(event, instance=TableExport(serializer_options={"delimiter": "|"}))
    assert form.fields["csv_delimiter"].initial == ","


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


# ---------- U030: TableExportForm._get_columns ----------


@pytest.mark.parametrize(
    "columns, expected",
    [
        (["state", "title"], ["state", "title"]),
        ([""], []),
        (["indicator", "title"], ["title"]),
        (["code", "title"], ["title"]),
        (["not_exist", "title"], ["title"]),
        (["title"], ["title"]),
    ],
    ids=[
        "U030-BB-01",
        "U030-BB-02",
        "U030-BB-09",
        "U030-BB-10",
        "U030-BB-11",
        "U030-BB-13",
    ],
)
def test_get_columns_bound(event, columns, expected):
    form = _form(event, data=_qd(columns=columns))
    assert form._get_columns() == expected


def test_U030_BB_12(event):
    form = _form(event, data=_qd(columns=[]))
    assert form._get_columns() == _default(form)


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


# ---------- U184: TableExportForm._get_ordering ----------


@pytest.mark.parametrize(
    "ordering, expected",
    [
        (["-title", "state"], ["-title", "state"]),
        (["title", "unknown", "actions"], ["title"]),
        (["title", "-title"], ["title"]),
        (["title", ""], ["title"]),
        ([], []),
        (SIX[:5], SIX[:5]),
        (["state"], ["state"]),
    ],
    ids=[
        "U184-BB-01",
        "U184-BB-06",
        "U184-BB-07",
        "U184-BB-08",
        "U184-BB-09",
        "U184-BB-10",
        "U184-BB-11",
    ],
)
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


@pytest.mark.xfail(
    reason="NGHI LỖI: không giới hạn MAX_SORT_LEVELS khi không có saved ordering",
    strict=True,
)
def test_U184_BB_12(event):
    form = _form(event, data=_qd(ordering=SIX))
    assert len(form._get_ordering()) <= 5
