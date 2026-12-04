import datetime as dt
import io

import pytest
from django.core.files import File
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.forms import ValidationError
from django.test import override_settings
from django.utils import timezone
from PIL import Image

from pretalx.common.forms.fields import (
    AvailabilitiesField,
    CssField,
    DateTimeField,
    ImageField,
    ProfilePictureField,
)
from tests.factories import ProfilePictureFactory, UserFactory

INVALID_IMAGE = (
    "Upload a valid image. The file you uploaded was either not an image or a "
    "corrupted image."
)


def _png_bytes():
    buf = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buf, format="PNG")
    return buf.getvalue()


def _png(name="a.png", size=None, content_type="image/png"):
    f = SimpleUploadedFile(name, _png_bytes(), content_type)
    if size is not None:
        f.size = size
    return f


def _messages(exc):
    return [str(m) for m in exc.value.messages]


# ---------- ImageField.validate (U324) ----------


def test_U324_BB_01():
    ImageField(required=False).validate(_png("A.PNG"))


def test_U324_BB_02(mocker):
    mock = mocker.patch("pretalx.common.forms.fields.validate_image")
    ImageField(required=False).validate(File(io.BytesIO(b"x"), name="x.png"))
    mock.assert_not_called()


def test_U324_BB_03():
    ImageField(required=False).validate(None)


def test_U324_BB_04():
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False).validate(SimpleUploadedFile("a.png", b"not an image"))
    assert INVALID_IMAGE in _messages(exc)


def test_U324_BB_05():
    with pytest.raises(ValidationError, match="This field is required."):
        ImageField(required=True).validate(None)


def test_U324_BB_06():
    svg = SimpleUploadedFile("a.svg", b"<svg></svg>", "image/svg+xml")
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False).validate(svg)
    assert _messages(exc) == [
        "This filetype (.svg) is not allowed, it has to be one of the following: "
        ".png, .jpg, .jpeg, .gif, .webp"
    ]


@pytest.mark.parametrize(
    "size", [10485760, 10485759], ids=["U324-BB-07", "U324-BB-08"]
)
def test_image_field_size_ok(size):
    ImageField(required=False, max_size=10485760).validate(_png(size=size))


def test_U324_BB_09():
    with pytest.raises(ValidationError) as exc:
        ImageField(required=False, max_size=10485760).validate(_png(size=10485761))
    assert _messages(exc) == ["Please do not upload files larger than 10.0MB!"]


# ---------- CssField.clean (U325) ----------


def _css(current="", required=False):
    field = CssField(required=required)
    field._current_text = current
    return field


def test_U325_BB_01():
    field = _css()
    assert field.clean([None, ""]) is None
    assert field._needs_validation_tail is True
    field.validate(None)


def test_U325_BB_02():
    with pytest.raises(ValidationError, match="This field is required."):
        _css(required=True).clean([None, ""])


def test_U325_BB_03():
    upload = SimpleUploadedFile("a.css", b"body{color:red}")
    assert _css().clean([upload, ""]) is upload


def test_U325_BB_04():
    result = _css().clean([None, "body{color:blue}"])
    assert isinstance(result, ContentFile)
    assert result.name == "custom.css"
    result.seek(0)
    assert result.read() == b"body{color:blue}"


def test_U325_BB_05():
    assert _css(current="body{color:red}").clean([None, "body{color:red}\r\n"]) is None


def test_U325_BB_06():
    assert _css().clean([False, ""]) is False


def test_U325_BB_07():
    # SAI_BANG_A: 'body{' hợp lệ với cssutils, dùng 'body{color:}' để gây lỗi parser
    with pytest.raises(ValidationError) as exc:
        _css().clean([None, "body{color:}"])
    assert _messages(exc)[0].startswith("Property: No property value found")


def test_U325_BB_08():
    with pytest.raises(ValidationError, match="Enter a list of values."):
        _css().clean("abc")


# ---------- CssField.has_changed (U269) ----------


def test_U269_BB_01():
    field = CssField(disabled=True)
    assert field.has_changed(None, [SimpleUploadedFile("a.css", b""), "x"]) is False


def test_U269_BB_02():
    assert CssField().has_changed(None, [SimpleUploadedFile("a.css", b""), ""]) is True


def test_U269_BB_03():
    initial = ContentFile(b"a{}", name="a.css")
    assert CssField().has_changed(initial, [None, "b{}"]) is True


def test_U269_BB_04():
    assert CssField().has_changed(None, None) is False


# ---------- ProfilePictureField.clean (U041) ----------


def test_U041_BB_01():
    field = ProfilePictureField(required=False, current_picture=None)
    assert field.clean({"action": "keep"}) is None


def test_U041_BB_02():
    field = ProfilePictureField(required=True, current_picture=object())
    assert field.clean({"action": "keep"}) is None


def test_U041_BB_03():
    assert ProfilePictureField(required=False).clean({"action": "remove"}) is False


@pytest.mark.django_db
def test_U041_BB_04():
    picture = ProfilePictureFactory()
    field = ProfilePictureField(user=picture.user, upload_only=False)
    assert field.clean({"action": f"select_{picture.pk}"}) == picture


@pytest.mark.django_db
@pytest.mark.parametrize(
    "upload_only, action, other_user",
    [(True, "select_7", False), (False, "select_abc", False), (False, None, True)],
    ids=["U041-BB-05", "U041-BB-10", "U041-BB-11"],
)
def test_profile_picture_invalid_selection(upload_only, action, other_user):
    user = UserFactory()
    if other_user:
        action = f"select_{ProfilePictureFactory().pk}"
    field = ProfilePictureField(user=user, upload_only=upload_only)
    with pytest.raises(ValidationError) as exc:
        field.clean({"action": action})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Invalid picture selection."]


def test_U041_BB_06():
    f = _png()
    assert ProfilePictureField(required=False).clean({"action": "upload", "file": f}) is f


def test_U041_BB_07():
    assert ProfilePictureField().clean(None) is None


@pytest.mark.xfail(
    reason="NGHI LỖI: action không hợp lệ bị bỏ qua im lặng (trả None)", strict=True
)
def test_U041_BB_08():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "foo"})
    assert exc.value.code == "invalid"


@pytest.mark.xfail(
    reason="NGHI LỖI: action=None gây AttributeError thay vì ValidationError/None",
    strict=True,
)
def test_U041_BB_09():
    try:
        result = ProfilePictureField().clean({"action": None})
    except ValidationError:
        return
    assert result is None


def test_U041_BB_12():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": None})
    assert exc.value.code == "required"
    assert _messages(exc) == ["No file was uploaded."]


def test_U041_BB_13():
    f = _png(content_type="application/pdf")
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": f})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please upload an image file (JPG, PNG, GIF, or WebP)."]


def test_U041_BB_14():
    f = SimpleUploadedFile("a.png", b"xx", "image/png")
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": f})
    assert INVALID_IMAGE in _messages(exc)


@pytest.mark.parametrize(
    "size", [10485760, 10485759], ids=["U041-BB-15", "U041-BB-16"]
)
def test_profile_picture_upload_size_ok(size):
    f = _png(size=size)
    assert ProfilePictureField().clean({"action": "upload", "file": f}) is f


def test_U041_BB_17():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": _png(size=10485761)})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please do not upload files larger than 10 MB!"]


# ---------- DateTimeField.to_python (U270) ----------


def test_U270_BB_01():
    assert DateTimeField().to_python("") is None


@override_settings(USE_TZ=True)
@pytest.mark.parametrize(
    "value",
    ["2024-05-01 10:00:00", dt.datetime(2024, 5, 1, 10, 0)],
    ids=["U270-BB-02", "U270-BB-03"],
)
def test_datetime_to_python_utc(value):
    timezone.activate("UTC")
    result = DateTimeField().to_python(value)
    assert result == dt.datetime(2024, 5, 1, 10, 0, tzinfo=dt.UTC)
    assert timezone.is_aware(result)


def test_U270_BB_04():
    with pytest.raises(ValidationError) as exc:
        DateTimeField().to_python("not a date")
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Enter a valid date/time."]


@pytest.mark.parametrize(
    "tz, value",
    [
        ("America/New_York", dt.datetime(9999, 12, 31, 23, 0)),
        ("America/New_York", "9999-12-31 19:00:00"),
        ("Europe/Berlin", "0001-01-01 00:53:27"),  # SAI_BANG_A: LMT +0:53:28
    ],
    ids=["U270-BB-05", "U270-BB-09", "U270-BB-10"],
)
def test_datetime_to_python_overflow(tz, value):
    timezone.activate(tz)
    with pytest.raises(ValidationError) as exc:
        DateTimeField().to_python(value)
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Enter a valid date/time."]


@pytest.mark.parametrize(
    "tz, value, expected_utc",
    [
        ("America/New_York", "9999-12-31 18:59:59", dt.datetime(9999, 12, 31, 23, 59, 59)),
        ("Europe/Berlin", "0001-01-01 01:00:00", None),
        ("America/New_York", "9999-12-31 18:59:58", None),
        ("Europe/Berlin", "0001-01-01 01:00:01", None),
    ],
    ids=["U270-BB-06", "U270-BB-07", "U270-BB-08", "U270-BB-11"],
)
def test_datetime_to_python_boundary_ok(tz, value, expected_utc):
    timezone.activate(tz)
    result = DateTimeField().to_python(value)
    assert timezone.is_aware(result)
    if expected_utc:
        assert result.astimezone(dt.UTC) == expected_utc.replace(tzinfo=dt.UTC)


# ---------- AvailabilitiesField._parse_availabilities_json (U228) ----------

A1 = {"start": "2024-01-01T10:00", "end": "2024-01-01T12:00"}
A2 = {"start": "2024-01-02T10:00", "end": "2024-01-02T12:00"}
A3 = {"start": "2024-01-03T10:00", "end": "2024-01-03T12:00"}


@pytest.mark.parametrize(
    "raw, expected",
    [
        ('{"availabilities": [%s, %s, %s]}', [A1, A2, A3]),
        ('{"availabilities": []}', []),
        ('{"availabilities": [%s]}', [A1]),
    ],
    ids=["U228-BB-01", "U228-BB-07", "U228-BB-08"],
)
def test_parse_availabilities_ok(raw, expected):
    import json

    if "%s" in raw:
        raw = raw % tuple(json.dumps(a) for a in expected)
    assert AvailabilitiesField()._parse_availabilities_json(raw) == expected


def test_U228_BB_02():
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json("{abc")
    assert exc.value.code == "invalid_json"
    assert _messages(exc)[0].startswith("Submitted availabilities are not valid JSON: ")


@pytest.mark.parametrize(
    "raw, detail",
    [
        ("[]", "Should be object, but is <class 'list'>"),
        ("{}", "`availabilities` should be a list, but is <class 'NoneType'>"),
        ('{"availabilities": {}}', "<class 'dict'>"),
    ],
    ids=["U228-BB-03", "U228-BB-04", "U228-BB-05"],
)
def test_parse_availabilities_invalid_format(raw, detail):
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json(raw)
    assert exc.value.code == "invalid_format"
    assert detail in _messages(exc)[0]


@pytest.mark.xfail(
    reason="NGHI LỖI: json.loads(None) gây TypeError, không được bắt", strict=True
)
def test_U228_BB_06():
    with pytest.raises(ValidationError) as exc:
        AvailabilitiesField()._parse_availabilities_json(None)
    assert exc.value.code == "invalid_json"
