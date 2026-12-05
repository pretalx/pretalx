# U327 (get_thumbnail_field_name) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "field_name, size, expected",
    [
        ("avatar", "default", "avatar_thumbnail"),
        ("avatar", "tiny", "avatar_thumbnail_tiny"),
        ("logo", "Default", "logo_thumbnail_Default"),
        ("logo", "", "logo_thumbnail_"),
    ],
    ids=["U327-BB-01", "U327-BB-02", "U327-BB-03", "U327-BB-04"],
)
def test_get_thumbnail_field_name(field_name, size, expected):
    img = SimpleNamespace(field=SimpleNamespace(name=field_name))
    assert get_thumbnail_field_name(img, size) == expected
