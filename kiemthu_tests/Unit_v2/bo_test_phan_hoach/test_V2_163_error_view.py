"""V2-163 (error_view) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: status_code (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U276 (error_view) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404
from django.test import RequestFactory
from pretalx.common.views.errors import (
    error_view,
    handle_500,
    handle_csrf_failure,
)


_rf = RequestFactory()


@pytest.mark.parametrize('code, expected_fn', [(4031, handle_csrf_failure), (500, handle_500)], ids=['U276-BB-01', 'U276-BB-02'])
def test_error_view_direct_handlers(code, expected_fn):
    assert error_view(code) is expected_fn


@pytest.mark.parametrize('code, target, exc_type, call_args, call_kwargs', [(404, 'handle_404', Http404, (), {})], ids=['U276-BB-03'])
def test_error_view_wrapped_handlers(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code


@pytest.mark.parametrize('codes', [(418,)], ids=['U276-BB-04'])
def test_error_view_unsupported_codes(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)
