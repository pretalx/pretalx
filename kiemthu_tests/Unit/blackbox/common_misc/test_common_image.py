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


@pytest.mark.django_db
def test_U052_BB_01(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save("a.png", ContentFile(_make_image_bytes((800, 600), "PNG")), save=True)
        orig_path = Path(event.logo.path)
        mock_thumb = mocker.patch("pretalx.common.image.create_thumbnail")
        spy_unlink = mocker.spy(Path, "unlink")
        process_image(image=event.logo)
        event.refresh_from_db()
        assert event.logo.name.endswith(".webp")
        spy_unlink.assert_called_once_with(orig_path)
        with Image.open(event.logo.path) as saved:
            assert saved.size == (800, 600)
        mock_thumb.assert_not_called()


@pytest.mark.django_db
def test_U052_BB_02(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save(
            "a.webp", ContentFile(_make_image_bytes((3000, 2000), "WEBP", orientation=6)), save=True
        )
        mock_thumb = mocker.patch("pretalx.common.image.create_thumbnail")
        spy_unlink = mocker.spy(Path, "unlink")
        process_image(image=event.logo, generate_thumbnail=True)
        event.refresh_from_db()
        with Image.open(event.logo.path) as saved:
            assert saved.size == (720, 1080)
        spy_unlink.assert_not_called()
        assert mock_thumb.call_count == 2
        assert mock_thumb.call_args_list[0].args == (event.logo, "tiny")
        assert mock_thumb.call_args_list[1].args == (event.logo, "default")
        assert "processed_img" in mock_thumb.call_args_list[0].kwargs


@pytest.mark.django_db
def test_U052_BB_03(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save("a.png", ContentFile(_make_image_bytes()), save=True)
        orig_name = event.logo.name
        mocker.patch("pretalx.common.image.load_img", side_effect=OSError("bad"))
        spy_log = mocker.spy(mocker.MagicMock(), "exception")
        spy_logger = mocker.patch("pretalx.common.image.logger.exception")
        assert process_image(image=event.logo) is None
        spy_logger.assert_called_once()
        assert "Failed to process image" in spy_logger.call_args.args[0]
        event.refresh_from_db()
        assert event.logo.name == orig_name


@pytest.mark.django_db
def test_U052_BB_04(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        sub = SubmissionFactory()
        q = QuestionFactory(event=sub.event, variant="file")
        ans = Answer.objects.create(question=q, submission=sub, answer="file")
        ans.answer_file.save("doc.txt", ContentFile(b"hello"), save=True)
        mocker.patch("pretalx.common.image.load_img", return_value=None)
        assert process_image(image=ans.answer_file) is None
        assert Path(ans.answer_file.path).exists()


@pytest.mark.django_db
def test_U052_BB_05(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        user = UserFactory()
        pic = ProfilePicture.objects.create(user=user)
        pic.avatar.save("a.png", ContentFile(_make_image_bytes()), save=True)
        pic.avatar_thumbnail.save("t.webp", ContentFile(_make_image_bytes()), save=True)
        pic.avatar_thumbnail_tiny.save("tt.webp", ContentFile(_make_image_bytes()), save=True)
        mocker.patch("pretalx.common.image.load_img", return_value=None)
        spy_save = mocker.spy(pic, "save")
        process_image(image=pic.avatar)
        pic.refresh_from_db()
        assert not pic.avatar
        assert not pic.avatar_thumbnail
        assert not pic.avatar_thumbnail_tiny
        spy_save.assert_called_once_with(
            update_fields=["avatar", "avatar_thumbnail_tiny", "avatar_thumbnail"]
        )


@pytest.mark.django_db
def test_U052_BB_06(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        user = UserFactory()
        pic = ProfilePicture.objects.create(user=user)
        pic.avatar.save("a.png", ContentFile(_make_image_bytes()), save=True)
        mocker.patch("pretalx.common.image.load_img", return_value=None)
        mocker.patch.object(pic.avatar, "delete", side_effect=RuntimeError("boom"))
        mock_log = mocker.patch("pretalx.common.image.logger.exception")
        process_image(image=pic.avatar)
        mock_log.assert_called_once()
        assert "Failed to delete undecodable image" in mock_log.call_args.args[0]


@pytest.mark.django_db
def test_U052_BB_07(mocker, tmp_path):
    with override_settings(MEDIA_ROOT=str(tmp_path)):
        event = EventFactory()
        event.logo.save("a.png", ContentFile(_make_image_bytes()), save=True)
        orig_path = Path(event.logo.path)
        mocker.patch("pretalx.common.image._save_image_as_webp", return_value=False)
        mock_thumb = mocker.patch("pretalx.common.image.create_thumbnail")
        assert process_image(image=event.logo, generate_thumbnail=True) is None
        assert orig_path.exists()
        mock_thumb.assert_not_called()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "size, orientation, expected_size, check_bounds",
    [
        ((1920, 500), None, (1920, 500), False),
        ((3000, 2000), 4, None, True),
        ((1919, 500), None, (1919, 500), False),
        ((1921, 500), None, (1920, 500), False),
        ((800, 1081), None, None, False),
        ((3000, 2000), 5, None, False),
    ],
    ids=[
        "U052-BB-08",
        "U052-BB-09",
        "U052-BB-10",
        "U052-BB-11",
        "U052-BB-12",
        "U052-BB-13",
    ],
)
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
