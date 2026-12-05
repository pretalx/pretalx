"""V2-028 (UploadView.post) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `file_obj.size`, `request.auth.has_any_write_permission()`, `request.data["file"]`, `file_obj.content_type`, `file_obj.name` (phần mở rộng), Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-028 (UploadView.post) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.exceptions import PermissionDenied, ValidationError

from pretalx.api.views import upload as upload_views
from pretalx.api.views.upload import UploadView

pytestmark = pytest.mark.unit


class _FakeCachedFile:
    def __init__(self, pk="abc-123"):
        self.pk = pk
        self.file = SimpleNamespace(save=lambda name, obj, save=False: None)
        self.saved_fields = None

    def save(self, update_fields=None):
        self.saved_fields = update_fields


def _make_request(file_obj=None, can_write=True):
    auth = SimpleNamespace(has_any_write_permission=lambda: can_write, token="tok1")
    data = {"file": file_obj} if file_obj is not None else {}
    return SimpleNamespace(auth=auth, data=data)


@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(upload_views.settings, "FILE_UPLOAD_DEFAULT_LIMIT", 1000, raising=False)
    monkeypatch.setattr(upload_views.SizeFileInput, "get_size_warning", staticmethod(lambda: "File too big"))
    monkeypatch.setattr(
        upload_views.CachedFile,
        "objects",
        SimpleNamespace(create=lambda **kw: _FakeCachedFile("cf-99")),
    )


def _make_view():
    return SimpleNamespace(
        allowed_types={
            "application/pdf": (".pdf",),
            "image/png": (".png",),
        }
    )


def test_V2_028_BB_01_no_write_permission():
    req = _make_request(can_write=False)
    with pytest.raises(PermissionDenied):
        UploadView.post(_make_view(), req)


def test_V2_028_BB_02_missing_file():
    req = _make_request(file_obj=None, can_write=True)
    with pytest.raises(ValidationError) as exc:
        UploadView.post(_make_view(), req)
    assert "No file has been submitted." in str(exc.value)


def test_V2_028_BB_03_file_too_large():
    f = SimpleNamespace(size=5000, content_type="application/pdf", name="a.pdf")
    with pytest.raises(ValidationError) as exc:
        UploadView.post(_make_view(), _make_request(file_obj=f))
    assert "File too big" in str(exc.value)


def test_V2_028_BB_04_disallowed_content_type():
    f = SimpleNamespace(size=100, content_type="application/x-executable", name="a.bin")
    with pytest.raises(ValidationError) as exc:
        UploadView.post(_make_view(), _make_request(file_obj=f))
    assert "Content type is not allowed." in str(exc.value)


def test_V2_028_BB_05_invalid_extension():
    f = SimpleNamespace(size=100, content_type="application/pdf", name="doc.exe")
    with pytest.raises(ValidationError) as exc:
        UploadView.post(_make_view(), _make_request(file_obj=f))
    assert "invalid extension" in str(exc.value)


def test_V2_028_BB_06_invalid_image(monkeypatch):
    def _bad_img(file_obj):
        raise DjangoValidationError("Bad image")

    monkeypatch.setattr(upload_views, "validate_image", _bad_img)
    f = SimpleNamespace(size=100, content_type="image/png", name="pic.png")
    with pytest.raises(ValidationError) as exc:
        UploadView.post(_make_view(), _make_request(file_obj=f))
    assert "Bad image" in str(exc.value)


def test_V2_028_BB_07_valid_image_with_charset_and_uppercase_ext(monkeypatch):
    called = []
    monkeypatch.setattr(upload_views, "validate_image", lambda f: called.append(f))
    f = SimpleNamespace(size=100, content_type="IMAGE/PNG; charset=binary", name="PIC.PNG")
    resp = UploadView.post(_make_view(), _make_request(file_obj=f))
    assert resp.status_code == 201
    assert resp.data == {"id": "file:cf-99"}
    assert len(called) == 1


def test_V2_028_BB_08_valid_pdf_non_image(monkeypatch):
    called = []
    monkeypatch.setattr(upload_views, "validate_image", lambda f: called.append(f))
    f = SimpleNamespace(size=500, content_type="application/pdf", name="slides.pdf")
    resp = UploadView.post(_make_view(), _make_request(file_obj=f))
    assert resp.status_code == 201
    assert resp.data == {"id": "file:cf-99"}
    assert called == []
