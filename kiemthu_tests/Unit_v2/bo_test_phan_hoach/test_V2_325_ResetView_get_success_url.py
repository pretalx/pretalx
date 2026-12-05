from types import SimpleNamespace

from django.urls import reverse

from pretalx.orga.views.auth import ResetView


def test_v2_325_bb_01_with_event():
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(slug="democon")))

    assert ResetView.get_success_url(view) == reverse(
        "orga:event.login", kwargs={"event": "democon"}
    )


def test_v2_325_bb_02_with_event_none():
    view = SimpleNamespace(request=SimpleNamespace(event=None))

    assert ResetView.get_success_url(view) == reverse("orga:login")


def test_v2_325_bb_03_without_event_attr():
    view = SimpleNamespace(request=SimpleNamespace())

    assert ResetView.get_success_url(view) == reverse("orga:login")
