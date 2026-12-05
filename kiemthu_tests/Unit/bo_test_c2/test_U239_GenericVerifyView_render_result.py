# U239 (GenericVerifyView.render_result) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views.verification import GenericVerifyView
from pretalx.person.domain.verification import KIND_CHANGE, KIND_VERIFY


pytestmark = pytest.mark.unit

class _DummyVerifyView(GenericVerifyView):
    def get_verification_page_url(self):
        return "/verify/"

    def get_account_settings_url(self):
        return "/settings/"

    def render_to_response(self, context, **response_kwargs):
        return context


@pytest.mark.parametrize(
    ("user", "kind", "error", "expected_target_email"),
    (
        (
            SimpleNamespace(email="old@example.com", pending_email="new@example.com"),
            KIND_CHANGE,
            None,
            "new@example.com",
        ),
        (
            SimpleNamespace(email="user@example.com", pending_email="new@example.com"),
            KIND_VERIFY,
            None,
            "user@example.com",
        ),
        (
            None,
            KIND_VERIFY,
            "invalid",
            None,
        ),
        (
            SimpleNamespace(email="user@example.com", pending_email="new@example.com"),
            KIND_CHANGE,
            "pending_expired",
            None,
        ),
    ),
)
def test_generic_verify_view_render_result_branches(
    user, kind, error, expected_target_email
):
    view = _DummyVerifyView()

    context = view.render_result(user, kind, error)

    assert context["error"] == error
    assert context["kind"] == kind
    assert context["target_email"] == expected_target_email
    assert context["verification_page_url"] == "/verify/"
    assert context["account_settings_url"] == "/settings/"
