# V2-271 (handle_csrf_failure) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.views import errors as errors_module
from pretalx.common.views.errors import handle_csrf_failure

pytestmark = pytest.mark.unit


def test_c2_branch_L101_L102_api_error_response_returned(monkeypatch):
    request = SimpleNamespace(path_info="/api/test/")
    api_resp = SimpleNamespace(status_code=403)
    calls = []

    def stub_api_error(req, detail, status_code):
        calls.append((req, detail, status_code))
        return api_resp

    monkeypatch.setattr(errors_module, "_api_error_response", stub_api_error)
    monkeypatch.setattr(
        errors_module,
        "_render_in_event_context",
        lambda *a, **kw: pytest.fail("should not render html for api error"),
    )

    result = handle_csrf_failure(request, reason="Invalid")
    assert result is api_resp
    assert calls == [(request, "CSRF Failed: Invalid", 403)]


def test_c2_branch_L101_L103_render_in_event_context_returned(monkeypatch):
    request = SimpleNamespace(path_info="/event/")
    html_resp = SimpleNamespace(status_code=403)
    csrf_calls = []

    monkeypatch.setattr(errors_module, "_api_error_response", lambda *a, **kw: None)
    monkeypatch.setattr(
        errors_module.csrf,
        "csrf_failure",
        lambda req, reason: (csrf_calls.append((req, reason)) or html_resp),
    )
    monkeypatch.setattr(
        errors_module,
        "_render_in_event_context",
        lambda req, render_fn: render_fn(),
    )

    result = handle_csrf_failure(request, reason="Cookie missing")
    assert result is html_resp
    assert csrf_calls == [(request, "Cookie missing")]
