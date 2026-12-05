"""V2-352 (SubmissionSpeakers.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.has_perm("submission.update_submission", self.object)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404, HttpResponse

from django.views.generic import FormView

from pretalx.orga.views.submission import SubmissionSpeakers

pytestmark = pytest.mark.unit

def test_V2_352_BB_01_with_permission_delegates_to_super(monkeypatch):
    super_resp = HttpResponse("ok")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(FormView, "post", super_mock)

    sub_obj = SimpleNamespace(pk=1, code="ABC")
    has_perm = MagicMock(return_value=True)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=has_perm))

    view = SubmissionSpeakers()
    view.object = sub_obj

    result = view.post(req, "x", code="ABC")

    assert result is super_resp
    has_perm.assert_called_once_with("submission.update_submission", sub_obj)
    super_mock.assert_called_once_with(req, "x", code="ABC")

def test_V2_352_BB_02_without_permission_raises_http404(monkeypatch):
    super_mock = MagicMock()
    monkeypatch.setattr(FormView, "post", super_mock)

    sub_obj = SimpleNamespace(pk=1, code="ABC")
    has_perm = MagicMock(return_value=False)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=has_perm))

    view = SubmissionSpeakers()
    view.object = sub_obj

    with pytest.raises(Http404):
        view.post(req)

    has_perm.assert_called_once_with("submission.update_submission", sub_obj)
    super_mock.assert_not_called()
