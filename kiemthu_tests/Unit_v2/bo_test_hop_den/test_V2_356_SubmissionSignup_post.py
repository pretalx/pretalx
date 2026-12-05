"""V2-356 (SubmissionSignup.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.capacity_form, request, *args, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.common.text.phrases import phrases

from pretalx.orga.views import submission as submission_views

from pretalx.orga.views.submission import SubmissionSignup

pytestmark = pytest.mark.unit

def test_V2_356_BB_01(monkeypatch):
    msg_calls = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: msg_calls.append((req, msg)),
    )

    form = MagicMock()
    form.is_valid.return_value = True
    req = SimpleNamespace()
    get_mock = MagicMock()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(
            orga_urls=SimpleNamespace(signup="/orga/ev/submissions/ABC/signup/")
        ),
        get=get_mock,
    )

    resp = SubmissionSignup.post(view, req)

    form.save.assert_called_once_with()
    assert msg_calls == [(req, phrases.base.saved)]
    assert resp.status_code == 302
    assert resp.url == "/orga/ev/submissions/ABC/signup/"
    get_mock.assert_not_called()

def test_V2_356_BB_02(monkeypatch):
    msg_calls = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: msg_calls.append((req, msg)),
    )

    form = MagicMock()
    form.is_valid.return_value = False
    req = SimpleNamespace()
    sentinel = object()
    get_mock = MagicMock(return_value=sentinel)
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(
            orga_urls=SimpleNamespace(signup="/orga/ev/submissions/ABC/signup/")
        ),
        get=get_mock,
    )

    resp = SubmissionSignup.post(view, req, "arg1", kw="v1")

    assert resp is sentinel
    form.save.assert_not_called()
    assert msg_calls == []
    get_mock.assert_called_once_with(req, "arg1", kw="v1")
