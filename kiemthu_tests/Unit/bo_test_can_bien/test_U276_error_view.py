# U276 (error_view) — Bộ test Cận biên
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


@pytest.mark.parametrize('codes', [(4030, 4032), (499, 501), (399, 401, 402, 405)], ids=['U276-BB-10', 'U276-BB-11', 'U276-BB-12'])
def test_error_view_unsupported_codes(codes):
    for code in codes:
        with pytest.raises(KeyError):
            error_view(code)
