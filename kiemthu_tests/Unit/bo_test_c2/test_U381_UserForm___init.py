# U381 (UserForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.person.interfaces.forms import auth as auth_forms


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("orga", (False, True))
def test_user_form_init_handles_keep_logged_in_and_event_kwarg(orga):
    request = RequestFactory().get("/")
    form = auth_forms.UserForm(
        request=request,
        hide_login=True,
        hide_register=True,
        no_buttons=True,
        password_reset_link="/reset/",
        success_url="/done/",
        orga=orga,
        event=SimpleNamespace(pk=1),
    )

    assert form.request is request
    assert form.is_registration is False
    assert form.hide_login is True
    assert form.hide_register is True
    assert form.no_buttons is True
    assert form.password_reset_link == "/reset/"
    assert form.success_url == "/done/"
    assert ("keep_logged_in" in form.fields) is orga
