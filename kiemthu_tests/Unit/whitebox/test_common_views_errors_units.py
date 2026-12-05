from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404
from django.test import RequestFactory

import pytest

from pretalx.common.views import errors

pytestmark = pytest.mark.unit


def test_error_view_returns_special_handlers_for_4031_and_500():
    assert errors.error_view(4031) is errors.handle_csrf_failure
    assert errors.error_view(500) is errors.handle_500


@pytest.mark.parametrize(
    ("status_code", "handler_name", "exc_type"),
    (
        (400, "handle_400", SuspiciousOperation),
        (403, "handle_403", PermissionDenied),
        (404, "handle_404", Http404),
    ),
)
def test_error_view_wraps_handler_with_expected_exception(
    monkeypatch, status_code, handler_name, exc_type
):
    captured = []

    def _fake_handler(request, exception=None):
        captured.append((request, exception))
        return f"handled-{status_code}"

    monkeypatch.setattr(errors, handler_name, _fake_handler)
    request = RequestFactory().get("/")

    view_func = errors.error_view(status_code)
    result = view_func(request, "extra-arg", slug="test")

    assert result == f"handled-{status_code}"
    assert len(captured) == 1
    assert captured[0][0] is request
    assert isinstance(captured[0][1], exc_type)
