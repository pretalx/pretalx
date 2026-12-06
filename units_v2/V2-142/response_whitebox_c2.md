# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-142` (`SubmissionConfirmView.dispatch`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_142_SubmissionConfirmView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-142-WB-01 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |
| P2 | V2-142-WB-02 | `START → 1 → 3 → 4 → EXIT` | L337→L339 (Sai); L339→L342 (Đúng) |
| P3 | V2-142-WB-03 | `START → 1 → 3 → 5 → EXIT` | L337→L339 (Sai); L339→L343 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-142-WB-01 | P1 | `test_submission_confirm_view_dispatch_anonymous_redirects` | request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=True); resp = user_views.SubmissionConfirmView().dispatch(request) | assert resp.status_code == 302; assert resp.content == b'login' | L337→L338 (Đúng) | Pass |
| V2-142-WB-02 | P2 | `test_submission_confirm_view_dispatch_without_perm_renders_error` | rendered = []; request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: False) (+3 thiết lập) | assert resp.content == b'err'; assert rendered == [('cfp/event/user_submission_confirm_error.html', {})] | L337→L339 (Sai); L339→L342 (Đúng) | Pass |
| V2-142-WB-03 | P3 | `test_submission_confirm_view_dispatch_with_perm_calls_super` | request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: True); view = user_views.SubmissionConfirmView() (+2 thiết lập) | assert resp.content == b'super-ok' | L337→L339 (Sai); L339→L343 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_142_SubmissionConfirmView_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_142_SubmissionConfirmView_dispatch.py
# U264 (SubmissionConfirmView.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.http import HttpResponse
from django.test import RequestFactory
from django.views.generic import TemplateView
from pretalx.cfp.views import user as user_views
from pretalx.submission.models import SubmissionStates


pytestmark = pytest.mark.unit

def _disable_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(
        transaction.Atomic, "__exit__", lambda self, exc_type, exc_val, exc_tb: False
    )

def _patch_messages(monkeypatch):
    recorded = []
    monkeypatch.setattr(
        user_views.messages,
        "success",
        lambda req, msg: recorded.append(("success", str(msg))),
    )
    monkeypatch.setattr(
        user_views.messages,
        "info",
        lambda req, msg: recorded.append(("info", str(msg))),
    )
    monkeypatch.setattr(
        user_views.messages,
        "error",
        lambda req, msg: recorded.append(("error", str(msg))),
    )
    return recorded

def _make_profile_post_view(monkeypatch, data=None):
    _disable_atomic(monkeypatch)
    msgs = _patch_messages(monkeypatch)
    redirects = []
    monkeypatch.setattr(
        user_views,
        "redirect",
        lambda to, **kw: redirects.append((to, kw)) or HttpResponse(status=302),
    )

    logged = []
    speaker = SimpleNamespace(
        pk=10,
        get_instance_data=lambda: {"name": "New"},
        log_action=lambda action, **kw: logged.append((action, kw)),
    )
    monkeypatch.setattr(
        user_views.SpeakerProfile,
        "objects",
        SimpleNamespace(
            with_user_data=lambda: SimpleNamespace(
                get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"name": "Old"})
            )
        ),
    )

    request = RequestFactory().post("/profile/", data=data or {})
    request.event = SimpleNamespace(slug="ev")
    request.user = SimpleNamespace(get_speaker=lambda ev: speaker)

    view = user_views.ProfileView()
    view.request = request
    view.__dict__["login_form"] = SimpleNamespace(is_bound=False, is_valid=lambda: False)
    view.__dict__["profile_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False
    )
    view.__dict__["questions_form"] = SimpleNamespace(
        is_bound=False, is_valid=lambda: False
    )
    return view, request, speaker, msgs, redirects, logged

def _make_edit_form_valid_setup(
    monkeypatch,
    *,
    state=SubmissionStates.SUBMITTED,
    adding=False,
    form_changed=False,
    qform_changed=False,
    formset=None,
    post_data=None,
    limit_message=None,
    access_code=None,
):
    _disable_atomic(monkeypatch)
    msgs = _patch_messages(monkeypatch)
    redirects = []
    monkeypatch.setattr(
        user_views,
        "redirect",
        lambda to, **kw: redirects.append(to) or HttpResponse(status=302),
    )
    applied = []
    monkeypatch.setattr(
        user_views,
        "apply_field_changes",
        lambda obj, changed: applied.append((obj, changed)),
    )
    monkeypatch.setattr(
        user_views,
        "reverse",
        lambda name, kwargs=None: f"/restart/{kwargs['event']}/{kwargs['code']}/",
    )
    monkeypatch.setattr(
        user_views.Submission,
        "all_objects",
        SimpleNamespace(
            get=lambda pk: SimpleNamespace(get_instance_data=lambda: {"title": "Old"})
        ),
    )

    logged = []
    instance = SimpleNamespace(
        pk=1,
        code="SUB1",
        state=state,
        access_code=access_code,
        _state=SimpleNamespace(adding=adding),
        get_instance_data=lambda: {"title": "New"},
        log_action=lambda action, **kw: logged.append((action, kw)),
    )
    form = SimpleNamespace(
        instance=instance,
        changed_data=["title"] if form_changed else [],
        has_changed=lambda: form_changed,
        save=lambda: None,
    )
    qform = SimpleNamespace(
        serialize_answers=lambda: {"q": "a"},
        has_changed=lambda: qform_changed,
        save=lambda: None,
    )

    request = RequestFactory().post("/edit/", data=post_data or {})
    request.event = SimpleNamespace(slug="ev")
    request.user = SimpleNamespace(pk=9)

    view = user_views.SubmissionsEditView()
    view.request = request
    view.args = ()
    view.kwargs = {}
    view.__dict__["object"] = SimpleNamespace(
        urls=SimpleNamespace(user_base="/user/sub/")
    )
    view.__dict__["formset"] = formset
    view.__dict__["qform"] = qform
    view.__dict__["submission_limit_message"] = limit_message
    monkeypatch.setattr(view, "save_formset", lambda obj: None)
    monkeypatch.setattr(
        view, "get", lambda req, *a, **kw: HttpResponse("invalid-formset")
    )
    return view, form, msgs, redirects, logged, applied


def test_submission_confirm_view_dispatch_anonymous_redirects(monkeypatch):
    monkeypatch.setattr(
        user_views, "get_login_redirect", lambda req: HttpResponse("login", status=302)
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=True)

    resp = user_views.SubmissionConfirmView().dispatch(request)

    assert resp.status_code == 302
    assert resp.content == b"login"


def test_submission_confirm_view_dispatch_without_perm_renders_error(monkeypatch):
    rendered = []
    monkeypatch.setattr(
        user_views,
        "render",
        lambda req, tpl, ctx: rendered.append((tpl, ctx)) or HttpResponse("err"),
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: False)
    view = user_views.SubmissionConfirmView()
    view.__dict__["submission"] = SimpleNamespace(code="ABC")

    resp = view.dispatch(request)

    assert resp.content == b"err"
    assert rendered == [("cfp/event/user_submission_confirm_error.html", {})]


def test_submission_confirm_view_dispatch_with_perm_calls_super(monkeypatch):
    monkeypatch.setattr(
        user_views.LoggedInEventPageMixin,
        "dispatch",
        lambda self, req, *a, **kw: HttpResponse("super-ok"),
    )
    request = RequestFactory().get("/confirm/")
    request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: True)
    view = user_views.SubmissionConfirmView()
    view.__dict__["submission"] = SimpleNamespace(code="ABC")

    resp = view.dispatch(request)

    assert resp.content == b"super-ok"
```
