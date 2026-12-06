"""V2-007 (ProfilePictureField.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [self, value, initial] → file.size (MAX_SIZE=10485760)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (kiểu), Input [self, value, initial] → action, required, current_picture, upload_only, Input [self, value, initial] → pk trong select_<pk>, Input [self, value, initial] → file (khi upload)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import io
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.forms import ValidationError
from PIL import Image
from pretalx.common.forms import fields as common_fields
from pretalx.common.forms.fields import ProfilePictureField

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


def _patch_profile_pictures(monkeypatch, pictures):
    class _DoesNotExist(Exception):
        pass

    def fake_get(*, pk, user):
        for pic in pictures:
            if pic.pk == pk and pic.user is user:
                return pic
        raise _DoesNotExist()

    monkeypatch.setattr(
        common_fields,
        "ProfilePicture",
        SimpleNamespace(
            DoesNotExist=_DoesNotExist,
            objects=SimpleNamespace(get=fake_get),
        ),
    )


def test_V2_007_BB_01():
    field = ProfilePictureField(required=False, current_picture=None)
    assert field.clean({"action": "keep"}) is None


def test_V2_007_BB_02():
    field = ProfilePictureField(required=True, current_picture=object())
    assert field.clean({"action": "keep"}) is None


def test_V2_007_BB_03():
    assert ProfilePictureField(required=False).clean({"action": "remove"}) is False


def test_V2_007_BB_04(monkeypatch):
    user = SimpleNamespace(pk=1)
    picture = SimpleNamespace(pk=7, user=user)
    _patch_profile_pictures(monkeypatch, [picture])
    field = ProfilePictureField(user=user, upload_only=False)
    assert field.clean({"action": f"select_{picture.pk}"}) == picture


@pytest.mark.parametrize(
    "upload_only, action, other_user",
    [(True, "select_7", False), (False, "select_abc", False), (False, None, True)],
    ids=["V2-007-BB-05", "V2-007-BB-10", "V2-007-BB-11"],
)
def test_profile_picture_invalid_selection(monkeypatch, upload_only, action, other_user):
    user = SimpleNamespace(pk=1)
    other_pic = SimpleNamespace(pk=8, user=SimpleNamespace(pk=2))
    _patch_profile_pictures(monkeypatch, [other_pic])
    if other_user:
        action = f"select_{other_pic.pk}"
    field = ProfilePictureField(user=user, upload_only=upload_only)
    with pytest.raises(ValidationError) as exc:
        field.clean({"action": action})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Invalid picture selection."]


def test_V2_007_BB_06():
    f = _png()
    assert ProfilePictureField(required=False).clean({"action": "upload", "file": f}) is f


def test_V2_007_BB_07():
    assert ProfilePictureField().clean(None) is None


# NGHI LỖI: action không hợp lệ bị bỏ qua im lặng (trả None)
def test_V2_007_BB_08():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "foo"})
    assert exc.value.code == "invalid"


# NGHI LỖI: action=None gây AttributeError thay vì ValidationError/None
def test_V2_007_BB_09():
    try:
        result = ProfilePictureField().clean({"action": None})
    except ValidationError:
        return
    assert result is None


def test_V2_007_BB_12():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": None})
    assert exc.value.code == "required"
    assert _messages(exc) == ["No file was uploaded."]


def test_V2_007_BB_13():
    f = _png(content_type="application/pdf")
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": f})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please upload an image file (JPG, PNG, GIF, or WebP)."]


def test_V2_007_BB_14():
    f = SimpleUploadedFile("a.png", b"xx", "image/png")
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": f})
    assert INVALID_IMAGE in _messages(exc)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize("size", [10485760, 10485759], ids=["V2-007-BB-15", "V2-007-BB-16"])
def test_profile_picture_upload_size_ok(size):
    f = _png(size=size)
    assert ProfilePictureField().clean({"action": "upload", "file": f}) is f


def test_V2_007_BB_17():
    with pytest.raises(ValidationError) as exc:
        ProfilePictureField().clean({"action": "upload", "file": _png(size=10485761)})
    assert exc.value.code == "invalid"
    assert _messages(exc) == ["Please do not upload files larger than 10 MB!"]
