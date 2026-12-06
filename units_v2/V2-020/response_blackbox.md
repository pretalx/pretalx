# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-020` (`FormLoggingMixin.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_020_FormLoggingMixin_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Skip_logging | P1: False; P2: True | — |
| _has_super (lớp cha có form_valid) | P1: có; P2: không -> _save_form | — |
| Self.object | P1: None; P2: đã tồn tại, có get_instance_data, _state.adding=False; P3: _state.adding=True; P4: không có get_instance_data | — |
| Action / permission_action | P1: create/update -> 'saved'; P2: delete -> 'deleted'; P3: khác/None -> không message | — |
| Form.has_changed() | P1: True; P2: False | — |
| Object.log_action | P1: có; P2: không | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-020-BB-01` | Phân hoạch | skip_logging: P2; _has_super (lớp cha có form_valid): P2 | View chỉ kế thừa FormLoggingMixin; form ModelForm hợp lệ; get_success_url='/ok/' | form_valid(form, skip_logging=True) | form.save() được gọi; self.object=form.instance; trả redirect 302 '/ok/'; không message, không log | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-02` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View kế thừa ModelFormMixin; self.object = Submission đã lưu title='A'; user orga; action='update' | form_valid(form) với form đổi title='B' | Trả kết quả super().form_valid(form); messages.success 'saved'; object.log_action('.update', person=user, orga=True, old_data={...title:'A'}, new_data={...title:'B'}); 1 ActivityLog mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-03` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P2; self.object: P1; action / permission_action: P1; form.has_changed(): P1; object.log_action: P1 | View chỉ kế thừa FormLoggingMixin; self.object=None; action='create'; get_success_url='/ok/' | form_valid(form) với form tạo mới hợp lệ, has_changed=True | Không truy vấn đối tượng cũ; _save_form lưu và redirect '/ok/'; messages.success 'saved'; log_action('.create', person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-04` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P3; action / permission_action: P2; form.has_changed(): P2; object.log_action: P1 | View không có thuộc tính action, permission_action='delete'; self.object chưa lưu (_state.adding=True) | form_valid(form) với form không thay đổi | Không gọi objects.get(pk=...); messages.success với phrases.base.deleted; không gọi log_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-05` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P4; action / permission_action: P3; form.has_changed(): P1; object.log_action: P1 | action='detail' (không có trong messages); object có log_action nhưng không có get_instance_data | form_valid(form) với form thay đổi | Không có messages.success; log_action(get_log_action(), person=user, orga=True) không có old_data/new_data | Đúng như kết quả mong đợi | **Pass** |
| `V2-020-BB-06` | Phân hoạch | skip_logging: P1; _has_super (lớp cha có form_valid): P1; self.object: P2; action / permission_action: P1; form.has_changed(): P1; object.log_action: P2 | action='update'; object có get_instance_data nhưng không có thuộc tính log_action | form_valid(form) với form thay đổi | messages.success 'saved'; không ghi log; trả result bình thường | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_020_FormLoggingMixin_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_020_FormLoggingMixin_form_valid.py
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
```
