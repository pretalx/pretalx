# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-142` (`SubmissionConfirmView.dispatch`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_142_SubmissionConfirmView_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user | P1: đăng nhập | P2: anonymous |
| Quyền submission.is_speaker_submission | P1: có | P2: không |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-142-BB-01` | Phân hoạch | request.user: P1; quyền submission.is_speaker_submission: P1 | user đăng nhập là speaker của submission | GET trang confirm | Gọi super().dispatch → trang confirm | Đúng như kết quả mong đợi | **Pass** |
| `V2-142-BB-02` | Phân hoạch | request.user: P2 | - | GET confirm submission (anonymous) | Redirect tới trang login (get_login_redirect) | Đúng như kết quả mong đợi | **Pass** |
| `V2-142-BB-03` | Phân hoạch | request.user: P1; quyền submission.is_speaker_submission: P2 | user đăng nhập không là speaker của submission | GET trang confirm | Render 'cfp/event/user_submission_confirm_error.html' (200) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_142_SubmissionConfirmView_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_142_SubmissionConfirmView_dispatch.py
"""V2-142 (SubmissionConfirmView.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user, quyền submission.is_speaker_submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.template.response import TemplateResponse
from django.test import RequestFactory

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionConfirmView

RF = RequestFactory()


def _dispatch_confirm(submission, user):
    request = RF.get("/confirm/")
    request.event = submission.event
    request.user = user
    view = SubmissionConfirmView()
    view.request = request
    view.args = ()
    view.kwargs = {"event": submission.event.slug, "code": submission.code}
    view.__dict__["submission"] = submission
    return view.dispatch(request, event=submission.event.slug, code=submission.code)


def test_V2_142_BB_01(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    user = SimpleNamespace(
        is_anonymous=False,
        has_perm=MagicMock(return_value=True),
    )
    monkeypatch.setattr(
        user_views.LoggedInEventPageMixin,
        "dispatch",
        lambda self, req, *a, **kw: TemplateResponse(req, [SubmissionConfirmView.template_name]),
    )
    resp = _dispatch_confirm(sub, user)
    assert resp.status_code == 200
    assert resp.template_name == [SubmissionConfirmView.template_name]
    user.has_perm.assert_called_once_with("submission.is_speaker_submission", sub)


def test_V2_142_BB_02(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    sentinel = HttpResponse("login")
    login = MagicMock(return_value=sentinel)
    monkeypatch.setattr(user_views, "get_login_redirect", login)
    assert _dispatch_confirm(sub, AnonymousUser()) is sentinel
    login.assert_called_once()


def test_V2_142_BB_03(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    user = SimpleNamespace(
        is_anonymous=False,
        has_perm=MagicMock(return_value=False),
    )
    render = MagicMock(return_value=HttpResponse())
    monkeypatch.setattr(user_views, "render", render)
    resp = _dispatch_confirm(sub, user)
    assert resp.status_code == 200
    assert render.call_args.args[1] == "cfp/event/user_submission_confirm_error.html"
```
