# U322 (EventStartpage.access_code) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.cfp.views.event import EventStartpage


pytestmark = pytest.mark.unit

class _DummyAccessCodeQuery:
    def __init__(self, result=None):
        self._result = result
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._result

def _make_view(url, query=None):
    view = EventStartpage()
    request = RequestFactory().get(url)
    request.event = SimpleNamespace(
        submitter_access_codes=query or _DummyAccessCodeQuery()
    )
    view.request = request
    return view


def test_event_startpage_access_code_returns_matching_code():
    expected = SimpleNamespace(code="VIP2026")
    query = _DummyAccessCodeQuery(result=expected)
    view = _make_view("/?access_code=VIP2026", query=query)

    result = view.access_code

    assert result is expected
    assert query.filter_kwargs == {"code__iexact": "VIP2026"}


@pytest.mark.parametrize("url", ("/", "/?access_code="))
def test_event_startpage_access_code_returns_none_when_missing_or_empty(url):
    query = _DummyAccessCodeQuery(result=SimpleNamespace(code="UNUSED"))
    view = _make_view(url, query=query)

    result = view.access_code

    assert result is None
    assert query.filter_kwargs is None
