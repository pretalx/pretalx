# U139 (CRUDView.get_url_pattern) — Bộ test Phân hoạch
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
