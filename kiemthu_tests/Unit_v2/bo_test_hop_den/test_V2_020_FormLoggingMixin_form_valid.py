"""V2-020 (FormLoggingMixin.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_logging, Input [self, form, skip_logging] → _has_super (lớp cha có form_valid), self.object, Input [self, form, skip_logging] → action / permission_action, form.has_changed(), object.log_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.contrib.auth.models import AnonymousUser
from django.shortcuts import redirect
from django.test import RequestFactory

from pretalx.common.text.phrases import phrases
from pretalx.common.views.generic import FormLoggingMixin

G = "pretalx.common.views.generic"

_rf = RequestFactory()


def _make_request(user=None, path="/"):
    request = _rf.post(path)
    request.user = user if user is not None else AnonymousUser()
    return request


def _make_view(view_class, request):
    view = view_class()
    view.request = request
    return view


class _Logging(FormLoggingMixin):
    object = None

    def get_success_url(self):
        return "/ok/"


class _SuperFormBase:
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.get_success_url())


class _ModelFormView(FormLoggingMixin, _SuperFormBase):
    action = "update"

    def get_success_url(self):
        return "/ok/"


def _form(instance, changed=True):
    return MagicMock(
        instance=instance,
        save=MagicMock(return_value=instance),
        has_changed=MagicMock(return_value=changed),
    )


def test_V2_020_BB_01(mocker):
    msgs = mocker.patch(f"{G}.messages")
    inst = MagicMock()
    form = _form(inst)
    view = _make_view(_Logging, _make_request())
    response = view.form_valid(form, skip_logging=True)
    form.save.assert_called_once_with()
    assert view.object is inst
    assert (response.status_code, response.url) == (302, "/ok/")
    msgs.success.assert_not_called()
    inst.log_action.assert_not_called()


def test_V2_020_BB_02(mocker):
    msgs = mocker.patch(f"{G}.messages")
    user = SimpleNamespace(pk=1, username="orga")

    class _DummySubmission:
        objects = MagicMock()

        def __init__(self, pk, title):
            self.pk = pk
            self.title = title
            self._state = SimpleNamespace(adding=False)
            self.log_action = MagicMock()

        def get_instance_data(self):
            return {"title": self.title}

    _DummySubmission.objects.get.return_value = SimpleNamespace(
        get_instance_data=lambda: {"title": "A"}
    )
    sub = _DummySubmission(pk=10, title="A")

    def _save():
        sub.title = "B"
        return sub

    form = MagicMock(
        instance=sub,
        save=MagicMock(side_effect=_save),
        has_changed=MagicMock(return_value=True),
    )
    view = _make_view(_ModelFormView, _make_request(user=user))
    view.object = sub
    response = view.form_valid(form)
    assert (response.status_code, response.url) == (302, "/ok/")
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    _DummySubmission.objects.get.assert_called_once_with(pk=10)
    args, kwargs = sub.log_action.call_args
    assert args == (".update",)
    assert (kwargs["person"], kwargs["orga"]) == (user, True)
    assert kwargs["old_data"]["title"] == "A"
    assert kwargs["new_data"]["title"] == "B"


def test_V2_020_BB_03(mocker):
    msgs = mocker.patch(f"{G}.messages")
    inst = MagicMock()
    view = _make_view(_Logging, _make_request())
    view.action = "create"
    response = view.form_valid(_form(inst))
    assert response.url == "/ok/"
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    inst.log_action.assert_called_once_with(
        ".create", person=view.request.user, orga=True
    )


def test_V2_020_BB_04(mocker):
    msgs = mocker.patch(f"{G}.messages")

    class _AddingObj:
        objects = MagicMock()
        _state = SimpleNamespace(adding=True)
        pk = None
        log_action = MagicMock()

        def get_instance_data(self):
            return {"title": "A"}

    obj = _AddingObj()
    view = _make_view(_Logging, _make_request())
    view.permission_action = "delete"
    view.object = obj
    view.form_valid(_form(obj, changed=False))
    _AddingObj.objects.get.assert_not_called()
    msgs.success.assert_called_once_with(view.request, phrases.base.deleted)
    obj.log_action.assert_not_called()


def test_V2_020_BB_05(mocker):
    msgs = mocker.patch(f"{G}.messages")

    class Obj:
        log_action = MagicMock()

    obj = Obj()
    view = _make_view(_Logging, _make_request())
    view.action = "detail"
    view.object = obj
    view.form_valid(_form(obj))
    msgs.success.assert_not_called()
    obj.log_action.assert_called_once_with(
        ".detail", person=view.request.user, orga=True
    )


def test_V2_020_BB_06(mocker):
    msgs = mocker.patch(f"{G}.messages")

    class Obj:
        objects = MagicMock()
        _state = SimpleNamespace(adding=False)
        pk = 1

        def get_instance_data(self):
            return {"title": "A"}

    obj = Obj()
    Obj.objects.get.return_value = obj
    view = _make_view(_Logging, _make_request())
    view.action = "update"
    view.object = obj
    response = view.form_valid(_form(obj))
    msgs.success.assert_called_once_with(view.request, phrases.base.saved)
    assert not hasattr(obj, "log_action")
    assert response.url == "/ok/"
