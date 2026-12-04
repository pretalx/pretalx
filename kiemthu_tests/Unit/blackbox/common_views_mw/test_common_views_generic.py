from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django import forms
from django.views.generic.edit import ModelFormMixin

from pretalx.common.models.log import ActivityLog
from pretalx.common.tables.table import PretalxTable
from pretalx.common.tables.filters import TableFilterSet
from pretalx.common.text.phrases import phrases
from pretalx.common.views.generic import (
    CreateOrUpdateView,
    CRUDView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.orga.tables.submission import SubmissionTable
from pretalx.submission.models import Submission
from tests.factories import EventFactory, SubmissionFactory, UserFactory
from tests.utils import make_orga_user, make_request, make_view

G = "pretalx.common.views.generic"


# ---------- FormLoggingMixin.form_valid (U062) ----------
class _Logging(FormLoggingMixin):
    object = None

    def get_success_url(self):
        return "/ok/"


def _form(instance, changed=True):
    return MagicMock(instance=instance, has_changed=MagicMock(return_value=changed))


def test_U062_BB_01(mocker):
    msgs = mocker.patch(f"{G}.messages")
    inst = MagicMock()
    form = _form(inst)
    view = make_view(_Logging, make_request(None))
    response = view.form_valid(form, skip_logging=True)
    form.save.assert_called_once_with()
    assert view.object is inst
    assert (response.status_code, response.url) == (302, "/ok/")
    msgs.success.assert_not_called()
    inst.log_action.assert_not_called()


class _SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["title"]


class _ModelFormView(FormLoggingMixin, ModelFormMixin):
    model = Submission
    action = "update"

    def get_success_url(self):
        return "/ok/"


@pytest.mark.django_db
def test_U062_BB_02(mocker):
    msgs = mocker.patch(f"{G}.messages")
    sub = SubmissionFactory(title="A")
    user = make_orga_user(sub.event)
    view = make_view(_ModelFormView, make_request(sub.event, user=user))
    view.object = sub
    spy = mocker.spy(sub, "log_action")
    before = ActivityLog.objects.count()
    response = view.form_valid(_SubmissionForm(data={"title": "B"}, instance=sub))
    assert (response.status_code, response.url) == (302, "/ok/")
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    args, kwargs = spy.call_args
    assert args == (".update",)
    assert (kwargs["person"], kwargs["orga"]) == (user, True)
    assert kwargs["old_data"]["title"] == "A"
    assert kwargs["new_data"]["title"] == "B"
    assert ActivityLog.objects.count() == before + 1


def test_U062_BB_03(mocker):  # không mark django_db: truy vấn DB sẽ báo lỗi
    msgs = mocker.patch(f"{G}.messages")
    inst = MagicMock()
    view = make_view(_Logging, make_request(None))
    view.action = "create"
    response = view.form_valid(_form(inst))
    assert response.url == "/ok/"
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    inst.log_action.assert_called_once_with(
        ".create", person=view.request.user, orga=True
    )


def test_U062_BB_04(mocker):  # không mark django_db: objects.get sẽ báo lỗi
    msgs = mocker.patch(f"{G}.messages")
    obj = Submission()
    log = mocker.patch.object(Submission, "log_action")
    view = make_view(_Logging, make_request(None))
    view.permission_action = "delete"
    view.object = obj
    view.form_valid(_form(obj, changed=False))
    msgs.success.assert_called_once_with(view.request, phrases.base.deleted)
    log.assert_not_called()


def test_U062_BB_05(mocker):
    msgs = mocker.patch(f"{G}.messages")

    class Obj:
        log_action = MagicMock()

    obj = Obj()
    view = make_view(_Logging, make_request(None))
    view.action = "detail"
    view.object = obj
    view.form_valid(_form(obj))
    msgs.success.assert_not_called()
    obj.log_action.assert_called_once_with(
        ".detail", person=view.request.user, orga=True
    )


def test_U062_BB_06(mocker):
    msgs = mocker.patch(f"{G}.messages")

    class Obj:
        objects = MagicMock()
        _state = SimpleNamespace(adding=False)
        pk = 1

        def get_instance_data(self):
            return {"title": "A"}

    obj = Obj()
    Obj.objects.get.return_value = obj
    view = make_view(_Logging, make_request(None))
    view.action = "update"
    view.object = obj
    response = view.form_valid(_form(obj))
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    assert not hasattr(obj, "log_action")
    assert response.url == "/ok/"


# ---------- CreateOrUpdateView.get_log_action (U343) ----------
@pytest.mark.parametrize(
    "action, expected",
    [("create", ".create"), ("update", ".update")],
    ids=["U343-BB-01", "U343-BB-02"],
)
def test_create_or_update_log_action(action, expected):
    view = CreateOrUpdateView()
    view.permission_action = action
    assert view.get_log_action() == expected
    if action == "update":  # các giá trị khác 'create' cùng lớp
        for other in ("delete", None, "Create"):
            view.permission_action = other
            assert view.get_log_action() == ".update"


# ---------- CRUDView.get_success_url / get_back_button (U238, U345) ----------
def _fake_reverse(name, kwargs=None):
    return f"R[{name}|{kwargs}]"


def _crud(mocker, path="/", action="update", detail_is_update=True, obj=None):
    mocker.patch(f"{G}.reverse", side_effect=_fake_reverse)

    class V(CRUDView):
        pass

    V.detail_is_update = detail_is_update
    view = make_view(V, make_request(None, path=path))
    view.action, view.url_name, view.namespace = action, "speaker", "orga"
    view.object = obj
    return view


def test_U238_BB_01(mocker):
    view = _crud(mocker, "/?next=/orga/event/democon/", "update", False)
    assert view.get_success_url() == "/orga/event/democon/"


def test_U238_BB_02(mocker):
    view = _crud(mocker, "/", "delete", True)
    assert view.get_success_url() == _fake_reverse("orga:speaker.list", {})


def test_U238_BB_03(mocker):
    view = _crud(mocker, "/", "update", False, obj=SimpleNamespace(pk=5))
    assert view.get_success_url() == _fake_reverse("orga:speaker.detail", {"pk": 5})


def test_U238_BB_04(mocker):
    view = _crud(mocker, "/?next=https://evil.com/", "delete", False)
    assert view.get_success_url() == _fake_reverse("orga:speaker.list", {})


def test_U345_BB_01(mocker):
    btn = _crud(mocker, "/?next=/orga/event/democon/talks/").get_back_button()
    assert btn.href == "/orga/event/democon/talks/"
    assert btn.label == phrases.base.back_button
    assert (btn.color, btn.icon) == ("secondary", None)


def test_U345_BB_02(mocker):
    for path in ("/", "/?next=https://evil.com"):
        btn = _crud(mocker, path).get_back_button()
        assert btn.href == _fake_reverse("orga:speaker.list", {})


# ---------- CRUDView.permission_object (U344) ----------
@pytest.mark.django_db
def test_U344_BB_01():
    class V(CRUDView):
        def get_generic_permission_object(self):
            return self.request.event

    event = EventFactory()
    view = make_view(V, make_request(event))
    view.action = "list"
    assert view.permission_object is event


def test_U344_BB_02():
    sub = object()
    for action in ("update", "detail", "delete"):
        view = make_view(CRUDView, make_request(None))
        view.action, view.object = action, sub
        assert view.permission_object is sub


# ---------- CRUDView.get_url_pattern (U139) ----------
@pytest.mark.parametrize(
    "detail_is_update, conv, field, base, action, expected",
    [
        (False, "int", "pk", "speakers", "list", "speakers/"),
        (False, "int", "pk", "speakers", "create", "speakers/new/"),
        (True, "int", "pk", "speakers", "detail", "speakers/<int:pk>/"),
        (False, "str", "code", "talks", "update", "talks/<str:code>/edit/"),
        (True, "int", "pk", "speakers", "delete", "speakers/<int:pk>/delete/"),
        # [NGHI LỖI] trong bảng nhưng kỳ vọng của bảng chính là None
        (False, "int", "pk", "speakers", "export", None),
    ],
    ids=[f"U139-BB-0{i}" for i in range(1, 7)],
)
def test_get_url_pattern(detail_is_update, conv, field, base, action, expected):
    V = type(
        "V",
        (CRUDView,),
        {"detail_is_update": detail_is_update, "path_converter": conv, "lookup_field": field},
    )
    assert V.get_url_pattern(base, action) == expected


# ---------- OrgaTableMixin ----------
class _Base:
    table_pagination = None

    def get_queryset(self):
        return "SUPER_QS"


class _Table(OrgaTableMixin, _Base):
    pass


def _table_view(path="/", table_class=None, headers=None, user=None, event=None, **attrs):
    request = make_request(event, user=user, path=path, headers=headers)
    view = make_view(_Table, request)
    view.table_class = table_class
    for key, value in attrs.items():
        setattr(view, key, value)
    return view


# U277 get_queryset
def test_U277_BB_01():
    assert _table_view().get_queryset() == "SUPER_QS"


def test_U277_BB_02(mocker):
    class T(PretalxTable):
        pass

    spy = mocker.spy(PretalxTable, "base_queryset")
    assert _table_view(table_class=T).get_queryset() == "SUPER_QS"
    spy.assert_not_called()


def test_U277_BB_03():
    class T(PretalxTable):
        @classmethod
        def base_queryset(cls, event, user):
            return ("BASE", event, user)

    event, user = object(), object()
    view = _table_view(table_class=T, user=user)
    view.request.event = event
    assert view.get_queryset() == ("BASE", event, user)


# U161 get_paginate_by
_NOATTR = object()


@pytest.mark.parametrize(
    "table_class, saved, paginate_by, max_page, query, expected",
    [
        (SubmissionTable, _NOATTR, _NOATTR, _NOATTR, "", None),
        (None, 100, 20, _NOATTR, "?page_size=30", 30),
        (None, None, None, 100, "?page_size=1000", 100),
        (None, _NOATTR, _NOATTR, None, "?page_size=1000", 1000),
        (None, 100, _NOATTR, _NOATTR, "?page_size=-5", 100),
        (None, None, 20, _NOATTR, "?page_size=abc", 20),
        (None, _NOATTR, _NOATTR, _NOATTR, "?page_size=1", 1),
        (None, _NOATTR, _NOATTR, _NOATTR, "?page_size=250", 250),
        (SubmissionTable, 0, None, _NOATTR, "", 50),
        (None, _NOATTR, None, _NOATTR, "?page_size=0", 50),
        (None, _NOATTR, _NOATTR, _NOATTR, "?page_size=2", 2),
        (None, _NOATTR, _NOATTR, _NOATTR, "?page_size=249", 249),
        (None, _NOATTR, _NOATTR, _NOATTR, "?page_size=251", 250),
        (None, 251, _NOATTR, _NOATTR, "", 250),
    ],
    ids=[f"U161-BB-{i:02d}" for i in range(1, 15)],
)
def test_get_paginate_by(settings, table_class, saved, paginate_by, max_page, query, expected):
    settings.MAX_PAGINATION_LIMIT = 250
    attrs = {
        k: v
        for k, v in (("_table_page_size", saved), ("paginate_by", paginate_by), ("max_page_size", max_page))
        if v is not _NOATTR
    }
    view = _table_view(path=f"/{query}", table_class=table_class, **attrs)
    assert view.get_paginate_by() == expected


# U346 _clamp_page_size
@pytest.mark.parametrize(
    "max_page, size, expected",
    [
        (_NOATTR, 30, 30),
        (100, 101, 100),
        (None, 5000, 5000),
        (_NOATTR, 250, 250),
        (0, 10, 10),
        (_NOATTR, 249, 249),
        (_NOATTR, 251, 250),
        (1, 10, 1),
    ],
    ids=[f"U346-BB-0{i}" for i in range(1, 9)],
)
def test_clamp_page_size(settings, max_page, size, expected):
    settings.MAX_PAGINATION_LIMIT = 250
    attrs = {} if max_page is _NOATTR else {"max_page_size": max_page}
    assert _table_view(**attrs)._clamp_page_size(size) == expected


# U347 get_table_kwargs
@pytest.mark.django_db
def test_U347_BB_01():
    event = EventFactory()
    user = make_orga_user(event)
    fs = TableFilterSet([])
    view = _table_view(event=event, user=user)
    view.filterset = fs
    kwargs = view.get_table_kwargs()
    assert kwargs["event"] is event
    assert kwargs["user"] is user
    assert kwargs["filterset"] is fs


def test_U347_BB_02():
    view = make_view(_Table, SimpleNamespace())
    kwargs = view.get_table_kwargs()
    assert kwargs["event"] is None and kwargs["user"] is None
    assert "filterset" not in kwargs


# U162 get_table_pagination
@pytest.fixture
def pref_setup(db, mocker):
    event = EventFactory()
    user = UserFactory()
    prefs = MagicMock()
    mocker.patch.object(type(user), "get_event_preferences", return_value=prefs)
    table = SimpleNamespace(name="submission", event=event, data=[])
    return event, user, prefs, table


def test_U162_BB_01(pref_setup):
    event, user, prefs, table = pref_setup
    table.is_dragsort = True
    view = _table_view(path="/?page_size=30", user=user, event=event)
    assert view.get_table_pagination(table) is False
    prefs.set.assert_not_called()


def test_U162_BB_02(pref_setup):
    event, user, prefs, table = pref_setup
    view = _table_view(path="/?paginate=0", user=user, event=event,
                       headers={"HX-Pretalx-Print": "1"})
    assert view.get_table_pagination(table) is False


def test_U162_BB_03(pref_setup, settings):
    settings.MAX_PAGINATION_LIMIT = 250
    event, user, prefs, table = pref_setup
    view = _table_view(path="/?paginate=0&page_size=30", user=user, event=event)
    result = view.get_table_pagination(table)
    assert result == {"per_page": 30}
    user.get_event_preferences.assert_called_once_with(event)
    prefs.set.assert_called_once_with("tables.submission.page_size", 30, commit=True)


def test_U162_BB_04(pref_setup):
    event, user, prefs, table = pref_setup
    view = _table_view(path="/?page_size=30", event=event)
    assert view.get_table_pagination(table) == {"per_page": 30}
    user.get_event_preferences.assert_not_called()


def test_U162_BB_05(pref_setup):
    event, user, prefs, table = pref_setup
    view = _table_view(path="/?page_size=30", user=user, event=event, table_pagination=False)
    assert view.get_table_pagination(table) is False
    prefs.set.assert_not_called()


@pytest.mark.parametrize(
    "size, saved",
    [("abc", None), ("1", 1), ("250", 250), ("0", None), ("251", 250)],
    ids=["U162-BB-06", "U162-BB-07", "U162-BB-08", "U162-BB-09", "U162-BB-10"],
)
def test_get_table_pagination_page_size(pref_setup, settings, size, saved):
    settings.MAX_PAGINATION_LIMIT = 250
    event, user, prefs, table = pref_setup
    view = _table_view(path=f"/?page_size={size}", user=user, event=event)
    result = view.get_table_pagination(table)
    assert isinstance(result, dict)
    if saved is None:
        prefs.set.assert_not_called()
    else:
        prefs.set.assert_called_once_with("tables.submission.page_size", saved, commit=True)
