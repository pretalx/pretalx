# U281 (_is_samesite_referer) — Bộ test Phân hoạch
import pytest
from django.test import RequestFactory
from pretalx.common.views.redirect import _is_samesite_referer


_rf = RequestFactory()


@pytest.mark.parametrize(
    "referer, expected",
    [
        ("https://pretalx.example.com/orga/", True),
        (None, False),
        ("http://pretalx.example.com/", False),
        ("https://evil.com/", False),
        ("https://pretalx.example.com:8443/", False),
    ],
    ids=[
        "U281-BB-01",
        "U281-BB-02",
        "U281-BB-04",
        "U281-BB-05",
        "U281-BB-06",
    ],
)
def test_is_samesite_referer(referer, expected):
    headers = {"Host": "pretalx.example.com"}
    if referer is not None:
        headers["Referer"] = referer
    req = _rf.get("/", secure=True, headers=headers)
    assert _is_samesite_referer(req) is expected


def test_U281_BB_03():
    for ref in ("", "/orga/"):
        req = _rf.get(
            "/", secure=True, headers={"Host": "pretalx.example.com", "Referer": ref}
        )
        assert _is_samesite_referer(req) is False
