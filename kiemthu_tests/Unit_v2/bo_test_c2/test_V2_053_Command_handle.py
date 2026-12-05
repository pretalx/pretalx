# U104 (Command.handle) — Bộ test Hộp trắng (C2)
from io import StringIO
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.db.transaction import Atomic
from pretalx.common.management.commands import init as init_mod


pytestmark = pytest.mark.unit

def _make_command(monkeypatch):
    monkeypatch.setattr(Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *args: None)
    cmd = init_mod.Command()
    cmd.stdout = StringIO()
    cmd.style = SimpleNamespace(
        SUCCESS=lambda text: f"[SUCCESS]{text}",
        ERROR=lambda text: f"[ERROR]{text}",
    )
    return cmd


def test_handle_non_interactive_missing_env_var_exits(monkeypatch):
    cmd = _make_command(monkeypatch)
    monkeypatch.setattr(init_mod, "environ", {})

    with pytest.raises(SystemExit) as exc:
        cmd.handle(interactive=False)

    assert exc.value.code == -1
    assert "DJANGO_SUPERUSER_EMAIL" in cmd.stdout.getvalue()


def test_handle_interactive_retries_validation_error_and_succeeds(monkeypatch):
    cmd = _make_command(monkeypatch)
    calls = []
    monkeypatch.setattr(
        init_mod,
        "call_command",
        lambda name, interactive: calls.append((name, interactive)),
    )
    admin_user = SimpleNamespace(id=1)
    monkeypatch.setattr(
        init_mod.User.objects,
        "order_by",
        lambda *args: SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(first=lambda: admin_user)
        ),
    )

    prompts = iter(["My Organiser", "bad slug", "good-slug"])
    monkeypatch.setattr(cmd, "get_nonempty", lambda prompt, env=None: next(prompts))

    attempts = 0

    def fake_create_organiser(*, name, slug, users):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise ValidationError(["Invalid slug"])
        return SimpleNamespace(slug=slug), SimpleNamespace(pk=7)

    monkeypatch.setattr(init_mod, "create_organiser_with_team", fake_create_organiser)
    monkeypatch.setattr(
        init_mod,
        "reverse",
        lambda name, kwargs=None: (
            "/orga/event/create/"
            if name == "orga:event.create"
            else f"/orga/{kwargs['organiser']}/teams/{kwargs['pk']}/"
        ),
    )

    cmd.handle(interactive=True)

    output = cmd.stdout.getvalue()
    assert calls == [("createsuperuser", True)]
    assert "abort this command at any time" in output
    assert "[ERROR]  Invalid slug" in output
    assert "/orga/event/create/" in output
    assert "/orga/good-slug/teams/7/" in output


def test_handle_non_interactive_validation_error_exits(monkeypatch):
    cmd = _make_command(monkeypatch)
    monkeypatch.setattr(
        init_mod,
        "environ",
        {
            "DJANGO_SUPERUSER_EMAIL": "admin@example.com",
            init_mod.organiser_name_env: "Org",
            init_mod.organiser_slug_env: "bad slug",
        },
    )
    monkeypatch.setattr(init_mod, "call_command", lambda *args, **kwargs: None)
    monkeypatch.setattr(
        init_mod.User.objects,
        "order_by",
        lambda *args: SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(first=lambda: SimpleNamespace(id=1))
        ),
    )
    monkeypatch.setattr(cmd, "get_nonempty", lambda prompt, env=None: "value")
    monkeypatch.setattr(
        init_mod,
        "create_organiser_with_team",
        lambda **kwargs: (_ for _ in ()).throw(ValidationError(["Bad slug"])),
    )

    with pytest.raises(SystemExit) as exc:
        cmd.handle(interactive=False)

    assert exc.value.code == -1
    assert "[ERROR]  Bad slug" in cmd.stdout.getvalue()
