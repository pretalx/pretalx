"""V2-032 (PretalxTable.configure) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): header HX-Pretalx-Print, GET ?print=, request.user.is_authenticated, GET ordering (prefixed_order_by_field), Input [self, request] → preferences đã lưu (ordering/columns/page_size)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import django_tables2 as tables
import pytest
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory

from pretalx.common.tables.table import PretalxTable
from pretalx.submission.models import Submission

_rf = RequestFactory()


class _Table(PretalxTable):
    default_columns = ("title",)
    pk = tables.Column(orderable=False, empty_values=())
    title = tables.Column(verbose_name="Title")
    state = tables.Column(verbose_name="State")
    actions = tables.Column(orderable=False, empty_values=())

    class Meta:
        model = Submission
        fields = ()


class _DummyQuerySet:
    def __init__(self, items=()):
        self.items = list(items)
        self.ordered_by = []
        self.query = SimpleNamespace(order_by=())

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, item):
        return self.items[item]

    def order_by(self, *fields):
        self.ordered_by.append(fields)
        self.query = SimpleNamespace(order_by=fields)
        return self


class _DummyPreferences:
    def __init__(self, initial=None):
        self.data = dict(initial or {})
        self.saved = []

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value, commit=False):
        self.data[key] = value
        self.saved.append((key, value, commit))

    def save(self):
        pass


def _make_user():
    prefs = _DummyPreferences()
    return SimpleNamespace(
        is_authenticated=True,
        get_event_preferences=lambda ev: prefs,
    )


def _make_request(event, user=None, path="/", headers=None):
    request = _rf.get(path, **({"headers": headers} if headers else {}))
    request.event = event
    request.user = user if user is not None else AnonymousUser()
    return request


def _t(data=(), extra=None, cls=_Table, **kwargs):
    kwargs.setdefault("has_update_permission", False)
    kwargs.setdefault("has_delete_permission", False)
    return cls(
        data=list(data) if isinstance(data, tuple) else data,
        extra_columns=extra or [],
        **kwargs,
    )


def _names(table):
    return [column.name for column in table.columns]


@pytest.fixture
def event():
    return SimpleNamespace(pk=1, slug="demo", name="Demo")


def _configure(event, user=None, path="/", headers=None, prefs=None):
    if prefs:
        preferences = user.get_event_preferences(event)
        for key, value in prefs.items():
            preferences.set(f"tables._Table.{key}", value)
    qs = _DummyQuerySet(
        [
            SimpleNamespace(pk=1, title="a", state="submitted"),
            SimpleNamespace(pk=2, title="b", state="submitted"),
        ]
    )
    table = _t([], event=event, user=user)
    table.data.data = qs
    request = _make_request(event, user=user, path=path, headers=headers)
    return table, table.configure(request)


def test_V2_032_BB_01(event):
    table, result = _configure(event)
    assert result is None
    assert _names(table) == ["pk", "title", "actions"]
    assert table._ordering_applied is False


def test_V2_032_BB_02(event):
    user = _make_user()
    table, _ = _configure(event, user, path="/?sort=-title")
    assert user.get_event_preferences(event).get("tables._Table.ordering") == ["-title"]
    assert table.data.data.query.order_by == ("-title", "pk")
    assert tuple(table._order_by) == ("-title",)
    assert table._ordering_applied is True


def test_V2_032_BB_03(event):
    user = _make_user()
    table, _ = _configure(event, user, path="/?sort=unknown")
    assert user.get_event_preferences(event).get("tables._Table.ordering") is None
    assert table._ordering_applied is False


def test_V2_032_BB_04(event):
    user = _make_user()
    prefs = {"ordering": ["state", "deleted_q"], "columns": ["state"], "page_size": 50}
    table, result = _configure(event, user, prefs=prefs)
    assert result == 50
    assert _names(table) == ["pk", "state", "actions"]
    assert tuple(table._order_by) == ("state",)
    assert table._ordering_applied is True
    assert user.get_event_preferences(event).get("tables._Table.ordering") == [
        "state",
        "deleted_q",
    ]


@pytest.mark.parametrize(
    "path, visible",
    [
        ("/?print=title&print=xxx", ["pk", "title", "actions"]),
        ("/?print=", ["pk", "state", "actions"]),
    ],
    ids=["V2-032-BB-05", "V2-032-BB-06"],
)
def test_configure_print(event, path, visible):
    user = _make_user()
    table, _ = _configure(
        event,
        user,
        path=path,
        headers={"HX-Pretalx-Print": "1"},
        prefs={"columns": ["state"]},
    )
    assert _names(table) == visible
