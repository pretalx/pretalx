from types import SimpleNamespace

from django.urls import reverse

from pretalx.orga.views.auth import ResetView


def test_v2_325_c2_branch_true_has_event():
    """Phủ nhánh L101->L102 (True): getattr(self.request, 'event', None) truthy."""
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(slug="pycon")))

    assert ResetView.get_success_url(view) == reverse(
        "orga:event.login", kwargs={"event": "pycon"}
    )


def test_v2_325_c2_branch_false_no_event():
    """Phủ nhánh L101->L105 (False): self.request không có event hoặc event là None."""
    view_none = SimpleNamespace(request=SimpleNamespace(event=None))
    view_missing = SimpleNamespace(request=SimpleNamespace())

    assert ResetView.get_success_url(view_none) == reverse("orga:login")
    assert ResetView.get_success_url(view_missing) == reverse("orga:login")
