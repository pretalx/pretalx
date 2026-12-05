# U326 (_save_image_as_webp) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db import models
from pretalx.common import image as image_mod


pytestmark = pytest.mark.unit

def _make_manager(returned_name):
    class _Query:
        def select_for_update(self):
            return self

        def filter(self, **kwargs):
            return self

        def values_list(self, *args, **kwargs):
            return self

        def first(self):
            return returned_name

    return _Query()

def _make_dummy_pil_image(orientation):
    calls = []
    return (
        SimpleNamespace(
            getexif=lambda: {274: orientation} if orientation is not None else {},
            thumbnail=lambda size, resample=None: calls.append(("thumbnail", size)),
            calls=calls,
        ),
        calls,
    )


@pytest.mark.parametrize(
    ("current_name", "expected_saved", "expected_deleted"),
    (
        ("orig.png", True, False),
        ("newer.png", False, True),
    ),
)
def test_save_image_as_webp_commits_or_discards(
    monkeypatch, current_name, expected_saved, expected_deleted
):
    monkeypatch.setattr(image_mod.transaction, "atomic", nullcontext)

    class DummyModel:
        _base_manager = _make_manager(current_name)

        def __init__(self):
            self.pk = 1
            self.saved_fields = None

        def save(self, update_fields=None):
            self.saved_fields = update_fields

    instance = DummyModel()
    deleted = []
    saved_files = []

    field = SimpleNamespace(
        instance=instance,
        field=SimpleNamespace(name="avatar"),
        name="avatar.webp",
        save=lambda name, content, save=False: saved_files.append((name, save)),
        storage=SimpleNamespace(delete=lambda name: deleted.append(name)),
    )
    source = SimpleNamespace(name="orig.png", field=SimpleNamespace(name="avatar"))
    img = SimpleNamespace(save=lambda buf, **kwargs: buf.write(b"webp-bytes"))

    result = image_mod._save_image_as_webp(img, field, "avatar.webp", source=source)

    assert result is expected_saved
    assert saved_files == [("avatar.webp", False)]
    if expected_saved:
        assert instance.saved_fields == ["avatar"]
        assert deleted == []
    else:
        assert instance.saved_fields is None
        assert deleted == ["avatar.webp"]
