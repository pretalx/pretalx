# U052 (process_image) — Bộ test Hộp trắng (C2)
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


def test_process_image_returns_when_unidentified_and_not_image_field(monkeypatch):
    monkeypatch.setattr(image_mod, "load_img", lambda img: None)
    image = SimpleNamespace(name="file.bin", field=models.FileField())

    assert image_mod.process_image(image=image) is None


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


def test_process_image_rotates_exif_saves_webp_unlinks_and_creates_thumbnails(
    monkeypatch, tmp_path
):
    from PIL import ImageOps

    src = tmp_path / "photo.png"
    src.write_bytes(b"png")

    img, calls = _make_dummy_pil_image(orientation=6)
    monkeypatch.setattr(image_mod, "load_img", lambda image: img)
    monkeypatch.setattr(ImageOps, "exif_transpose", lambda im, in_place=True: None)
    monkeypatch.setattr(image_mod, "_save_image_as_webp", lambda *a, **kw: True)
    monkeypatch.setattr(image_mod, "THUMBNAIL_SIZES", {"default": (10, 10)})
    thumbs = []
    monkeypatch.setattr(
        image_mod,
        "create_thumbnail",
        lambda image, size, processed_img=None: thumbs.append(size),
    )

    instance = SimpleNamespace(avatar="field")
    image = SimpleNamespace(
        path=str(src),
        instance=instance,
        field=SimpleNamespace(name="avatar"),
    )

    image_mod.process_image(image=image, generate_thumbnail=True)

    # Orientation 6 swaps (max_w, max_h)
    expected_swapped = (
        image_mod.settings.IMAGE_DEFAULT_MAX_HEIGHT,
        image_mod.settings.IMAGE_DEFAULT_MAX_WIDTH,
    )
    assert calls == [("thumbnail", expected_swapped)]
    assert not src.exists()
    assert thumbs == ["default"]


def test_process_image_returns_early_when_save_fails_and_skips_unlink_for_webp(
    monkeypatch, tmp_path
):
    from PIL import ImageOps

    src_webp = tmp_path / "already.webp"
    src_webp.write_bytes(b"webp")

    img, calls = _make_dummy_pil_image(orientation=1)
    monkeypatch.setattr(image_mod, "load_img", lambda image: img)
    monkeypatch.setattr(ImageOps, "exif_transpose", lambda im, in_place=True: None)
    thumbs = []
    monkeypatch.setattr(
        image_mod,
        "create_thumbnail",
        lambda image, size, processed_img=None: thumbs.append(size),
    )

    instance = SimpleNamespace(avatar="field")
    image = SimpleNamespace(
        path=str(src_webp),
        instance=instance,
        field=SimpleNamespace(name="avatar"),
    )

    monkeypatch.setattr(image_mod, "_save_image_as_webp", lambda *a, **kw: False)
    image_mod.process_image(image=image, generate_thumbnail=True)
    assert thumbs == []

    monkeypatch.setattr(image_mod, "_save_image_as_webp", lambda *a, **kw: True)
    image_mod.process_image(image=image, generate_thumbnail=False)
    assert src_webp.exists()
    assert thumbs == []
    assert calls[0][1] == (
        image_mod.settings.IMAGE_DEFAULT_MAX_WIDTH,
        image_mod.settings.IMAGE_DEFAULT_MAX_HEIGHT,
    )
