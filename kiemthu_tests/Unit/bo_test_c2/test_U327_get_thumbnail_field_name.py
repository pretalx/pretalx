# U327 (get_thumbnail_field_name) — Bộ test Hộp trắng (C2)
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


def test_process_image_deletes_unidentified_image_and_thumbnails(monkeypatch):
    monkeypatch.setattr(image_mod, "load_img", lambda img: None)
    monkeypatch.setattr(image_mod, "THUMBNAIL_SIZES", {"default": (10, 10), "tiny": (5, 5), "missing": (1, 1)})

    deleted = []
    saved = []
    thumb_default = SimpleNamespace(delete=lambda save=False: deleted.append("default"))
    thumb_tiny = None

    class DummyMeta:
        @staticmethod
        def get_field(name):
            if name == "avatar_thumbnail_missing":
                raise FieldDoesNotExist()
            return name

    instance = SimpleNamespace(
        _meta=DummyMeta(),
        avatar_thumbnail=thumb_default,
        avatar_thumbnail_tiny=thumb_tiny,
        save=lambda update_fields=None: saved.append(update_fields),
    )
    image = SimpleNamespace(
        name="bad.png",
        field=SimpleNamespace(__class__=models.ImageField, name="avatar"),
        instance=instance,
        delete=lambda save=False: deleted.append("avatar"),
    )
    # Ensure isinstance(image.field, models.ImageField) is True
    img_field = models.ImageField()
    img_field.name = "avatar"
    image.field = img_field

    image_mod.process_image(image=image)

    assert deleted == ["avatar", "default"]
    assert saved == [["avatar", "avatar_thumbnail"]]
