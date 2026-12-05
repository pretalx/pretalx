# U193 (get_client_ip) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.person.interfaces.forms import auth as auth_forms


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("trusted_proxy_count", "forwarded_for", "remote_addr", "expected"),
    (
        (0, "1.1.1.1, 2.2.2.2", "9.9.9.9", "9.9.9.9"),
        (1, None, "9.9.9.9", "9.9.9.9"),
        (2, "1.1.1.1", "9.9.9.9", "9.9.9.9"),
        (2, "1.1.1.1, 2.2.2.2, 3.3.3.3", "9.9.9.9", "2.2.2.2"),
    ),
)
def test_get_client_ip_branches(
    settings, trusted_proxy_count, forwarded_for, remote_addr, expected
):
    settings.TRUSTED_PROXY_COUNT = trusted_proxy_count
    headers = {"REMOTE_ADDR": remote_addr}
    if forwarded_for is not None:
        headers["HTTP_X_FORWARDED_FOR"] = forwarded_for
    request = RequestFactory().get("/", **headers)

    assert auth_forms.get_client_ip(request) == expected
