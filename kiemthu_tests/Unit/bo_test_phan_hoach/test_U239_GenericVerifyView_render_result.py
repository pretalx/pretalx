# U239 (GenericVerifyView.render_result) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.views.verification import GenericVerifyView
from tests.utils import make_request, make_view


class _DummyVerifyView(GenericVerifyView):
    template_name = "orga/auth/verify.html"

    def get_verification_page_url(self):
        return "/verify/"

    def get_account_settings_url(self):
        return "/account/"


@pytest.mark.parametrize(
    "has_user, kind, error, expected_email",
    [
        (True, "change", None, "b@x.org"),
        (True, "verify", None, "a@x.org"),
        (False, None, "invalid", None),
    ],
    ids=["U239-BB-01", "U239-BB-02", "U239-BB-03"],
)
def test_render_result(has_user, kind, error, expected_email):
    req = make_request(None)
    view = make_view(_DummyVerifyView, req)
    user = (
        SimpleNamespace(email="a@x.org", pending_email="b@x.org") if has_user else None
    )
    resp = view.render_result(user, kind, error)
    assert resp.status_code == 200
    assert resp.context_data["target_email"] == expected_email
    assert resp.context_data["kind"] == kind
    assert resp.context_data["error"] == error
