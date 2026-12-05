"""V2-007 (ProfilePictureField.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [self, value, initial] → file.size (MAX_SIZE=10485760)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (kiểu), Input [self, value, initial] → action, required, current_picture, upload_only, Input [self, value, initial] → pk trong select_<pk>, Input [self, value, initial] → file (khi upload)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def _css(current="", required=False):
    field = CssField(required=required)
    field._current_text = current
    return field

A1 = {"start": "2024-01-01T10:00", "end": "2024-01-01T12:00"}

A2 = {"start": "2024-01-02T10:00", "end": "2024-01-02T12:00"}

A3 = {"start": "2024-01-03T10:00", "end": "2024-01-03T12:00"}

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('size', [10485760, 10485759], ids=['U041-BB-15', 'U041-BB-16'])
def test_profile_picture_upload_size_ok(size):
    f = _png(size=size)
    assert ProfilePictureField().clean({"action": "upload", "file": f}) is f

def test_U041_BB_17():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": _png(size=10485761)})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please do not upload files larger than 10 MB!"]
