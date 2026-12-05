from contextlib import nullcontext
from types import SimpleNamespace

import pytest

from pretalx.common import tasks

pytestmark = pytest.mark.unit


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


@pytest.mark.parametrize("name", (None, "avatar.png"))
def test_task_process_image_processes_when_name_matches_or_omitted(monkeypatch, name):
    image = SimpleNamespace(name="avatar.png", path="/tmp/avatar.png")
    processed = []
    monkeypatch.setattr(
        "pretalx.common.image.get_image_for_model", lambda **kwargs: image
    )
    monkeypatch.setattr(
        "pretalx.common.image.process_image",
        lambda **kwargs: processed.append(kwargs),
    )
    monkeypatch.setattr(tasks, "scopes_disabled", nullcontext)

    tasks.task_process_image(
        model="User", pk=1, field="avatar", generate_thumbnail=False, name=name
    )

    assert processed == [{"image": image, "generate_thumbnail": False}]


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


def test_task_cleanup_file_returns_for_unknown_model():
    tasks.task_cleanup_file(
        model="UnknownModel", pk=1, field="avatar", path="/tmp/file.png"
    )


def _patch_user_objects(monkeypatch, instance):
    manager = SimpleNamespace(
        filter=lambda **kwargs: SimpleNamespace(first=lambda: instance)
    )
    monkeypatch.setattr("pretalx.person.models.User.objects", manager)
    monkeypatch.setattr(tasks, "scopes_disabled", nullcontext)


def test_task_cleanup_file_keeps_file_still_referenced(monkeypatch, tmp_path):
    target = tmp_path / "keep.png"
    target.write_text("data", encoding="utf-8")
    instance = SimpleNamespace(avatar=SimpleNamespace(path=str(target)))
    _patch_user_objects(monkeypatch, instance)

    deleted = []
    monkeypatch.setattr(tasks, "default_storage", SimpleNamespace(delete=deleted.append))

    tasks.task_cleanup_file(model="User", pk=1, field="avatar", path=str(target))

    assert deleted == []
    assert target.exists()


@pytest.mark.parametrize("has_instance", (False, True))
def test_task_cleanup_file_deletes_existing_unreferenced_file(
    monkeypatch, tmp_path, has_instance
):
    target = tmp_path / "old.png"
    target.write_text("data", encoding="utf-8")
    instance = (
        SimpleNamespace(avatar=SimpleNamespace(path=str(tmp_path / "new.png")))
        if has_instance
        else None
    )
    _patch_user_objects(monkeypatch, instance)

    deleted = []
    monkeypatch.setattr(tasks, "default_storage", SimpleNamespace(delete=deleted.append))

    tasks.task_cleanup_file(model="User", pk=1, field="avatar", path=str(target))

    assert deleted == [str(target)]


def test_task_cleanup_file_skips_missing_and_logs_delete_error(
    monkeypatch, tmp_path, caplog
):
    _patch_user_objects(monkeypatch, None)
    deleted = []
    monkeypatch.setattr(tasks, "default_storage", SimpleNamespace(delete=deleted.append))

    missing = tmp_path / "missing.png"
    tasks.task_cleanup_file(model="User", pk=1, field="avatar", path=str(missing))
    assert deleted == []

    existing = tmp_path / "locked.png"
    existing.write_text("data", encoding="utf-8")

    def fail_delete(path):
        raise OSError("permission denied")

    monkeypatch.setattr(tasks, "default_storage", SimpleNamespace(delete=fail_delete))
    tasks.task_cleanup_file(model="User", pk=1, field="avatar", path=str(existing))

    assert f"Deleting file {existing} failed." in caplog.text
