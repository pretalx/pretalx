# U157 (task_cleanup_file) — Bộ test Hộp trắng (C2)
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


def test_task_cleanup_file_returns_for_unknown_model():
    tasks.task_cleanup_file(
        model="UnknownModel", pk=1, field="avatar", path="/tmp/file.png"
    )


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
