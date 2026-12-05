# U326 (_save_image_as_webp) — Bộ test Phân hoạch
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
import pytest
from django.core.files.base import ContentFile
from django.test import override_settings
from PIL import ExifTags, Image
from pretalx.common.image import _save_image_as_webp, get_thumbnail_field_name, process_image
from pretalx.event.models import Event
from pretalx.person.models import ProfilePicture
from pretalx.submission.models import Answer
from tests.factories import EventFactory, QuestionFactory, SubmissionFactory, UserFactory


def _make_image_bytes(size=(10, 10), fmt="PNG", orientation=None):
    img = Image.new("RGB", size, color="red")
    buf = BytesIO()
    kwargs = {"format": fmt}
    if orientation is not None:
        exif = img.getexif()
        exif[ExifTags.Base.Orientation] = orientation
        kwargs["exif"] = exif
    img.save(buf, **kwargs)
    return buf.getvalue()


@pytest.mark.django_db
def test_U326_BB_01(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save("a.png", ContentFile(_make_image_bytes()), save=True)
        img = Image.new("RGB", (10, 10))
        spy_save = mocker.spy(img, "save")
        assert _save_image_as_webp(img, event.logo, "a.webp", source=event.logo) is True
        spy_save.assert_called_once()
        assert spy_save.call_args.kwargs == {
            "format": "WEBP",
            "quality": 95,
            "method": 6,
            "lossless": False,
        }
        event.refresh_from_db()
        assert event.logo.name.endswith(".webp")


@pytest.mark.django_db
def test_U326_BB_02(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save("a.png", ContentFile(_make_image_bytes()), save=True)
        Event.objects.filter(pk=event.pk).update(logo="img/b.png")
        spy_del = mocker.spy(event.logo.storage, "delete")
        img = Image.new("RGB", (10, 10))
        assert _save_image_as_webp(img, event.logo, "a.webp", source=event.logo) is False
        spy_del.assert_called_once()
        event.refresh_from_db()
        assert event.logo.name == "img/b.png"


@pytest.mark.django_db
def test_U326_BB_03(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        pic = ProfilePicture.objects.create(user=UserFactory())
        pic.avatar.save("a.png", ContentFile(_make_image_bytes()), save=True)
        ProfilePicture.objects.filter(pk=pic.pk).delete()
        spy_del = mocker.spy(pic.avatar.storage, "delete")
        img = Image.new("RGB", (10, 10))
        assert _save_image_as_webp(img, pic.avatar, "a.webp", source=pic.avatar) is False
        spy_del.assert_called_once()
