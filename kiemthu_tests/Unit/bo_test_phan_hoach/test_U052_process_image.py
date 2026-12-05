# U052 (process_image) — Bộ test Phân hoạch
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
