# U052 (process_image) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('size, orientation, expected_size, check_bounds', [((1920, 500), None, (1920, 500), False), ((3000, 2000), 4, None, True), ((1919, 500), None, (1919, 500), False), ((1921, 500), None, (1920, 500), False), ((800, 1081), None, None, False), ((3000, 2000), 5, None, False)], ids=['U052-BB-08', 'U052-BB-09', 'U052-BB-10', 'U052-BB-11', 'U052-BB-12', 'U052-BB-13'])
def test_process_image_boundaries(mocker, tmp_path, size, orientation, expected_size, check_bounds):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save(
            "a.png", ContentFile(_make_image_bytes(size, "PNG", orientation=orientation)), save=True
        )
        orig_path = Path(event.logo.path)
        spy_unlink = mocker.spy(Path, "unlink")
        process_image(image=event.logo)
        event.refresh_from_db()
        with Image.open(event.logo.path) as saved:
            if expected_size:
                assert saved.size == expected_size
            elif size == (800, 1081):
                assert saved.height == 1080
            elif orientation == 5:
                assert saved.width <= 1080 and saved.height <= 1920
                assert saved.height > saved.width
            elif check_bounds:
                assert saved.width <= 1920 and saved.height <= 1080
        if size == (1919, 500):
            assert event.logo.name.endswith(".webp")
            spy_unlink.assert_called_once_with(orig_path)
