# U281 (_is_samesite_referer) — Bộ test Hộp trắng (C2)
import pytest
from django.test import RequestFactory
from pretalx.common.views.redirect import _is_samesite_referer


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("referer", "expected"),
    (
        (None, False),
        ("/relative/path", False),
        ("https://", False),
        ("http://testserver/other/", True),
        ("https://testserver/other/", False),
        ("http://evil.example/other/", False),
    ),
)
def test_is_samesite_referer_branches(referer, expected):
    headers = {"HTTP_REFERER": referer} if referer is not None else {}
    request = RequestFactory().get("/target/", **headers)

    assert _is_samesite_referer(request) is expected
