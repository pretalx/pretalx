# U322 (EventStartpage.access_code) — Bộ test Phân hoạch
import pytest
from pretalx.cfp.views.event import EventStartpage
from tests.factories import EventFactory, SubmitterAccessCodeFactory
from tests.utils import make_request, make_view


@pytest.mark.django_db
@pytest.mark.parametrize(
    "query, found",
    [("?access_code=secret", True), ("", False), ("?access_code=nope", False)],
    ids=["U322-BB-01", "U322-BB-02", "U322-BB-03"],
)
def test_startpage_access_code(query, found):
    event = EventFactory()
    code = SubmitterAccessCodeFactory(event=event, code="SECRET")
    view = make_view(EventStartpage, make_request(event, path="/" + query))
    assert view.access_code == (code if found else None)
