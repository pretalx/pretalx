# U161 (OrgaTableMixin.get_paginate_by) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('table_class, saved, paginate_by, max_page, query, expected', [(None, _NOATTR, _NOATTR, _NOATTR, '?page_size=1', 1), (None, _NOATTR, _NOATTR, _NOATTR, '?page_size=250', 250), (SubmissionTable, 0, None, _NOATTR, '', 50), (None, _NOATTR, None, _NOATTR, '?page_size=0', 50), (None, _NOATTR, _NOATTR, _NOATTR, '?page_size=2', 2), (None, _NOATTR, _NOATTR, _NOATTR, '?page_size=249', 249), (None, _NOATTR, _NOATTR, _NOATTR, '?page_size=251', 250), (None, 251, _NOATTR, _NOATTR, '', 250)], ids=['U161-BB-07', 'U161-BB-08', 'U161-BB-09', 'U161-BB-10', 'U161-BB-11', 'U161-BB-12', 'U161-BB-13', 'U161-BB-14'])
def test_get_paginate_by(settings, table_class, saved, paginate_by, max_page, query, expected):
    settings.MAX_PAGINATION_LIMIT = 250
    attrs = {
        k: v
        for k, v in (("_table_page_size", saved), ("paginate_by", paginate_by), ("max_page_size", max_page))
        if v is not _NOATTR
    }
    view = _table_view(path=f"/{query}", table_class=table_class, **attrs)
    assert view.get_paginate_by() == expected
