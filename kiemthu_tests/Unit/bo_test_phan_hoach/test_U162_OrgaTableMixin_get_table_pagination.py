# U162 (OrgaTableMixin.get_table_pagination) — Bộ test Phân hoạch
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

class _Logging(FormLoggingMixin):
    object = None

    def get_success_url(self):
        return "/ok/"

def _form(instance, changed=True):
    return MagicMock(instance=instance, has_changed=MagicMock(return_value=changed))

class _SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["title"]

class _ModelFormView(FormLoggingMixin, ModelFormMixin):
    model = Submission
    action = "update"

    def get_success_url(self):
        return "/ok/"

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

_NOATTR = object()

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


@pytest.mark.parametrize('size, saved', [('abc', None)], ids=['U162-BB-06'])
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
