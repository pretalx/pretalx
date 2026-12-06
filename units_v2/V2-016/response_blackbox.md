# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-016` (`ProfileView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_016_ProfileView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| POST form | P1: 'cancel_email_change'; P2: login form; P3: profile form; P4: questions form | P5: không form nào bound/hợp lệ |
| Login_form.email_change_requested | P1: True; P2: False | — |
| 'contact_email' in changed_data | P1: có; P2: không | — |
| Profile/questions has_changed | P1: True; P2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-016-BB-01` | Phân hoạch | POST form: P1 | user có email change đang chờ | POST form=cancel_email_change | cancel_email_change(user) được gọi; message success email_change_cancelled; redirect tới cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-02` | Phân hoạch | POST form: P2; login_form.email_change_requested: P1; 'contact_email' in changed_data: P2 | user đăng nhập | POST login form: email mới + old_password đúng, contact_email không đổi | Lưu login form; messages.info email_confirmation_sent chứa email mới; không log_action; message saved; redirect cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-03` | Phân hoạch | POST form: P2; login_form.email_change_requested: P2; 'contact_email' in changed_data: P1 | user đăng nhập | POST login form chỉ đổi contact_email (email không đổi) | Không có messages.info; speaker.log_action('pretalx.user.profile.update', old_data, new_data); message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-04` | Phân hoạch | POST form: P3; profile/questions has_changed: P1 | user đăng nhập có profile | POST form=profile name='New' | profile lưu name='New'; log_action 'pretalx.user.profile.update'; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-05` | Phân hoạch | POST form: P4; profile/questions has_changed: P2 | event có câu hỏi speaker, user đã trả lời | POST form=questions với answer giống cũ | Lưu questions form; không tạo log; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-06` | Phân hoạch | POST form: P5 | - | POST form=profile dữ liệu không hợp lệ (name rỗng bắt buộc) | Trả về super().get(): render lại trang 200 có lỗi form, không lưu | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_016_ProfileView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_016_ProfileView_post.py
"""V2-016 (ProfileView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST form, login_form.email_change_requested, 'contact_email' in changed_data, profile/questions has_changed
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.db import transaction
from django.test import RequestFactory
from django.urls import reverse
from django.views.generic import TemplateView

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import ProfileView
from pretalx.common.text.phrases import phrases


RF = RequestFactory()
PW = "Correct1!"


class _DummySpeaker:
    def __init__(self, event, user, *, pk=10, name="Old"):
        self.pk = pk
        self.event = event
        self.user = user
        self.name = name

    def get_instance_data(self):
        return {"name": self.name}

    def log_action(self, *args, **kwargs):
        return None


@pytest.fixture(autouse=True)
def _disable_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(
        transaction.Atomic, "__exit__", lambda self, exc_type, exc_val, exc_tb: False
    )


@pytest.fixture
def msgs(mocker):
    return mocker.patch.object(user_views, "messages")


@pytest.fixture
def speaker(monkeypatch):
    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(pk=5, email="a@x.org")
    spk = _DummySpeaker(event, user, pk=10, name="Old")
    user.get_speaker = lambda ev: spk
    monkeypatch.setattr(
        user_views.SpeakerProfile.objects,
        "with_user_data",
        lambda: SimpleNamespace(
            get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"name": "Old"})
        ),
    )
    return spk


def _profile_view(speaker, data=None):
    method = "post" if data is not None else "get"
    request = getattr(RF, method)("/", data or {})
    request.event = speaker.event
    request.user = speaker.user
    view = ProfileView()
    view.request = request
    view.args = ()
    view.kwargs = {"event": speaker.event.slug}
    view.__dict__["login_form"] = SimpleNamespace(is_bound=False, is_valid=lambda: False)
    view.__dict__["profile_form"] = SimpleNamespace(is_bound=False, is_valid=lambda: False)
    view.__dict__["questions_form"] = SimpleNamespace(is_bound=False, is_valid=lambda: False)
    return view, request


def _user_url(event):
    return reverse("cfp:event.user.view", kwargs={"event": event.slug})


def _login_data(**kw):
    return {
        "form": "login",
        "email": "a@x.org",
        "old_password": "",
        "password": "",
        "password_repeat": "",
        "contact_email": "",
    } | kw


def test_V2_016_BB_01(speaker, msgs, mocker):
    cancel = mocker.patch.object(user_views, "cancel_email_change")
    view, request = _profile_view(speaker, {"form": "cancel_email_change"})
    resp = view.post(request)
    cancel.assert_called_once_with(speaker.user)
    msgs.success.assert_called_once_with(request, phrases.base.email_change_cancelled)
    assert resp.url == _user_url(speaker.event)


def test_V2_016_BB_02(speaker, msgs, mocker):
    log = mocker.spy(_DummySpeaker, "log_action")
    data = _login_data(email="new@x.org", old_password=PW)
    view, request = _profile_view(speaker, data)
    view.__dict__["login_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=lambda: None,
        email_change_requested=True,
        changed_data=["email"],
        cleaned_data={"email": "new@x.org"},
    )
    resp = view.post(request)
    msgs.info.assert_called_once()
    assert "new@x.org" in str(msgs.info.call_args.args[1])
    log.assert_not_called()
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)


def test_V2_016_BB_03(speaker, msgs, mocker):
    log = mocker.spy(_DummySpeaker, "log_action")
    data = _login_data(contact_email="c@x.org")
    view, request = _profile_view(speaker, data)
    view.__dict__["login_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=lambda: None,
        email_change_requested=False,
        changed_data=["contact_email"],
        cleaned_data={"email": "a@x.org"},
    )
    resp = view.post(request)
    msgs.info.assert_not_called()
    log.assert_called_once()
    assert log.call_args.args[1] == "pretalx.user.profile.update"
    assert {"old_data", "new_data"} <= set(log.call_args.kwargs)
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)


def test_V2_016_BB_04(speaker, msgs, mocker):
    log = mocker.spy(_DummySpeaker, "log_action")
    event = speaker.event
    view, request = _profile_view(
        speaker, {"form": "profile", "name": "New", "biography": "bio"}
    )

    def _save_profile():
        speaker.name = "New"

    view.__dict__["profile_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=_save_profile,
        has_changed=lambda: True,
        instance=speaker,
    )
    resp = view.post(request)
    assert speaker.name == "New"
    assert log.call_args.args[1] == "pretalx.user.profile.update"
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(event)


def test_V2_016_BB_05(speaker, msgs, mocker):
    log = mocker.spy(_DummySpeaker, "log_action")
    save = mocker.MagicMock()
    view, request = _profile_view(speaker, {"form": "questions", "question_1": "same"})
    view.__dict__["questions_form"] = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: True,
        save=save,
        has_changed=lambda: False,
        serialize_answers=lambda: {"1": "same"},
    )
    resp = view.post(request)
    save.assert_called_once()
    log.assert_not_called()
    msgs.success.assert_called_once_with(request, phrases.base.saved)
    assert resp.url == _user_url(speaker.event)


def test_V2_016_BB_06(speaker, msgs, monkeypatch):
    view, request = _profile_view(speaker, {"form": "profile", "name": ""})
    profile_form = SimpleNamespace(
        is_bound=True,
        is_valid=lambda: False,
        errors={"name": ["This field is required."]},
    )
    view.__dict__["profile_form"] = profile_form
    monkeypatch.setattr(
        TemplateView,
        "get",
        lambda self, req, *a, **kw: SimpleNamespace(
            status_code=200,
            context_data={"profile_form": self.profile_form},
        ),
    )
    resp = view.post(request)
    assert resp.status_code == 200
    assert resp.context_data["profile_form"].errors
    assert speaker.name == "Old"
    msgs.success.assert_not_called()
```
