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


@pytest.mark.parametrize(
    "code, expected_fn",
    [
        (4031, handle_csrf_failure),
        (500, handle_500),
        (4031, handle_csrf_failure),
        (500, handle_500),
    ],
    ids=["U276-BB-01", "U276-BB-02", "U276-BB-05", "U276-BB-06"],
)
def test_error_view_direct_handlers(code, expected_fn):
    assert error_view(code) is expected_fn


@pytest.mark.parametrize(
    "code, target, exc_type, call_args, call_kwargs",
    [
        (404, "handle_404", Http404, (), {}),
        (400, "handle_400", SuspiciousOperation, (), {}),
        (403, "handle_403", PermissionDenied, (), {}),
        (404, "handle_404", Http404, ("x",), {"a": 1}),
    ],
    ids=["U276-BB-03", "U276-BB-07", "U276-BB-08", "U276-BB-09"],
)
def test_error_view_wrapped_handlers(
    mocker, code, target, exc_type, call_args, call_kwargs
):
    req = _rf.get("/")
    spy = mocker.spy(__import__("pretalx.common.views.errors", fromlist=[target]), target)
    resp = error_view(code)(req, *call_args, **call_kwargs)
    spy.assert_called_once()
    assert isinstance(spy.call_args.kwargs["exception"], exc_type)
    assert resp.status_code == code


@pytest.mark.parametrize(
    "codes",
    [
        (418,),
        (4030, 4032),
        (499, 501),
        (399, 401, 402, 405),
    ],
    ids=["U276-BB-04", "U276-BB-10", "U276-BB-11", "U276-BB-12"],
)
def test_error_view_unsupported_codes(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)
