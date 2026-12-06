"""V2-163 (error_view) — Bộ test Hộp trắng (C2) đạt 100% nhánh (4/4 nhánh).

Kiểm thử trực tiếp `pretalx.common.views.errors.error_view(status_code)`:
  - Nhánh L109→L110 (Đúng): status_code == 4031 → trả về handle_csrf_failure
  - Nhánh L109→L111 (Sai) + L111→L112 (Đúng): status_code == 500 → trả về handle_500
  - Nhánh L109→L111 (Sai) + L111→L113 (Sai): status_code ∈ {400, 403, 404} → trả về
    hàm bao error_view_function gọi handler tương ứng kèm ngoại lệ tương ứng.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404

from pretalx.common.views import errors as error_views
from pretalx.common.views.errors import error_view

pytestmark = pytest.mark.unit


def test_V2_163_c2_csrf_4031_returns_handle_csrf_failure():
    """Phủ nhánh L109→L110 (Đúng): status_code == 4031."""
    assert error_view(4031) is error_views.handle_csrf_failure


def test_V2_163_c2_500_returns_handle_500():
    """Phủ nhánh L109→L111 (Sai) và L111→L112 (Đúng): status_code == 500."""
    assert error_view(500) is error_views.handle_500


@pytest.mark.parametrize(
    ("status_code", "handler_attr", "exc_cls"),
    [
        (400, "handle_400", SuspiciousOperation),
        (403, "handle_403", PermissionDenied),
        (404, "handle_404", Http404),
    ],
)
def test_V2_163_c2_4xx_returns_wrapper_calling_handler(
    monkeypatch, status_code, handler_attr, exc_cls
):
    """Phủ nhánh L109→L111 (Sai) và L111→L113 (Sai): status_code 400/403/404."""
    captured = {}

    def fake_handler(request, exception=None):
        captured["request"] = request
        captured["exception"] = exception
        return f"handled-{status_code}"

    monkeypatch.setattr(error_views, handler_attr, fake_handler)
    view_fn = error_view(status_code)
    req = SimpleNamespace(path=f"/{status_code}")

    result = view_fn(req)

    assert result == f"handled-{status_code}"
    assert captured["request"] is req
    assert isinstance(captured["exception"], exc_cls)
