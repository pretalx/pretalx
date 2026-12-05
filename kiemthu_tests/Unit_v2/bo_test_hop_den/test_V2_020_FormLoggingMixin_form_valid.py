"""V2-020 (FormLoggingMixin.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_logging, Input [self, form, skip_logging] → _has_super (lớp cha có form_valid), self.object, Input [self, form, skip_logging] → action / permission_action, form.has_changed(), object.log_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
