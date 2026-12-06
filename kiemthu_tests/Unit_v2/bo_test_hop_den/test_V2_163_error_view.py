"""V2-163 (error_view) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): status_code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404
from django.test import RequestFactory
from pretalx.common.views.errors import (
    error_view,
    handle_500,
    handle_csrf_failure,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()

@pytest.mark.parametrize('code, expected_fn', [(4031, handle_csrf_failure), (500, handle_500)], ids=['V2-163-BB-01', 'V2-163-BB-02'])
def test_error_view_direct_handlers(code, expected_fn):
    assert error_view(code) is expected_fn

@pytest.mark.parametrize('code, target, exc_type, call_args, call_kwargs', [(404, 'handle_404', Http404, (), {})], ids=['V2-163-BB-03'])
def test_error_view_wrapped_handlers(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code

@pytest.mark.parametrize('codes', [(418,)], ids=['V2-163-BB-04'])
def test_error_view_unsupported_codes(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('code, expected_fn', [(4031, handle_csrf_failure), (500, handle_500)], ids=['V2-163-BB-05', 'V2-163-BB-06'])
def test_error_view_direct_handlers_bva(code, expected_fn):
    assert error_view(code) is expected_fn

@pytest.mark.parametrize('code, target, exc_type, call_args, call_kwargs', [(400, 'handle_400', SuspiciousOperation, (), {}), (403, 'handle_403', PermissionDenied, (), {}), (404, 'handle_404', Http404, ('x',), {'a': 1})], ids=['V2-163-BB-07', 'V2-163-BB-08', 'V2-163-BB-09'])
def test_error_view_wrapped_handlers_bva(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code

@pytest.mark.parametrize('codes', [(4030, 4032), (499, 501), (399, 401, 402, 405)], ids=['V2-163-BB-10', 'V2-163-BB-11', 'V2-163-BB-12'])
def test_error_view_unsupported_codes_bva(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)
