# U210 (task_process_image) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from pretalx.common import tasks


pytestmark = pytest.mark.unit

def _patch_user_objects(monkeypatch, instance):
    manager = SimpleNamespace(
        filter=lambda **kwargs: SimpleNamespace(first=lambda: instance)
    )
    monkeypatch.setattr("pretalx.person.models.User.objects", manager)
    monkeypatch.setattr(tasks, "scopes_disabled", nullcontext)


def test_task_process_image_returns_when_image_missing_or_name_mismatch(monkeypatch):
    called = []
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: None
    )
    monkeypatch.setattr(
        "pretalx.common.image.process_image", lambda **kwargs: called.append(kwargs)
    )

    tasks.task_process_image(
        model="User", pk=1, field="avatar", generate_thumbnail=True
    )

    image = SimpleNamespace(name="actual.png", path="/tmp/actual.png")
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: image
    )
    tasks.task_process_image(
        model="User", pk=1, field="avatar", generate_thumbnail=True, name="other.png"
    )

    assert called == []


@pytest.mark.parametrize("exc_type", (OSError, SyntaxError, ValueError))
def test_task_process_image_logs_processing_errors(monkeypatch, caplog, exc_type):
    image = SimpleNamespace(name="avatar.png", path="/tmp/avatar.png")
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: image
    )

    def fail(**kwargs):
        raise exc_type("bad image")

    monkeypatch.setattr("pretalx.common.image.process_image", fail)
    monkeypatch.setattr(tasks, "scopes_disabled", nullcontext)

    tasks.task_process_image(
        model="User", pk=1, field="avatar", generate_thumbnail=True
    )

    assert "Could not process image /tmp/avatar.png" in caplog.text
