# U235 (task_generate_thumbnails) — Bộ test Hộp trắng (C2)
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


def test_task_generate_thumbnails_returns_when_no_image(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: None
    )
    monkeypatch.setattr(
        "pretalx.common.image.create_thumbnail",
        lambda image, size: created.append((image, size)),
    )

    tasks.task_generate_thumbnails(model="User", pk=1, field="avatar")

    assert created == []


def test_task_generate_thumbnails_creates_and_logs_errors(monkeypatch, caplog):
    image = SimpleNamespace(name="avatar.png", path="/tmp/avatar.png")
    created = []
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: image
    )
    monkeypatch.setattr("pretalx.common.image.THUMBNAIL_SIZES", ("tiny", "large"))
    monkeypatch.setattr(tasks, "scopes_disabled", nullcontext)

    def fake_create(img, size):
        if size == "large":
            raise ValueError("bad thumbnail")
        created.append((img, size))

    monkeypatch.setattr("pretalx.common.image.create_thumbnail", fake_create)

    tasks.task_generate_thumbnails(model="User", pk=1, field="avatar")

    assert created == [(image, "tiny")]
    assert "Could not regenerate large thumbnail for /tmp/avatar.png" in caplog.text
