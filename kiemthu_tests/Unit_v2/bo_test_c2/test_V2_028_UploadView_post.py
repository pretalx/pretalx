# V2-028 (UploadView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.exceptions import PermissionDenied, ValidationError

from pretalx.api.views import upload as upload_views
from pretalx.api.views.upload import UploadView

pytestmark = pytest.mark.unit


class _FakeCachedFile:
    def __init__(self, pk="cf-c2"):
        self.pk = pk
        self.file = SimpleNamespace(save=lambda name, obj, save=False: None)

    def save(self, update_fields=None):
        pass


@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(upload_views.settings, "FILE_UPLOAD_DEFAULT_LIMIT", 1000, raising=False)
    monkeypatch.setattr(upload_views.SizeFileInput, "get_size_warning", staticmethod(lambda: "Too big"))
    monkeypatch.setattr(
        upload_views.CachedFile,
        "objects",
        SimpleNamespace(create=lambda **kw: _FakeCachedFile("cf-c2")),
    )


def _view():
    return SimpleNamespace(
        allowed_types={"application/pdf": (".pdf",), "image/png": (".png",)}
    )


def _req(file_obj=None, can_write=True):
    return SimpleNamespace(
        auth=SimpleNamespace(has_any_write_permission=lambda: can_write, token="tok"),
        data={"file": file_obj} if file_obj is not None else {},
    )


def test_c2_L57_true_permission_denied():
    """Phủ nhánh: L57->L58 (Đúng)."""
    with pytest.raises(PermissionDenied):
        UploadView.post(_view(), _req(can_write=False))


def test_c2_L60_true_no_file():
    """Phủ nhánh: L57->L59 (Sai), L60->L61 (Đúng)."""
    with pytest.raises(ValidationError):
        UploadView.post(_view(), _req(file_obj=None))


def test_c2_L62_true_size_exceeded():
    """Phủ nhánh: L60->L62 (Sai), L62->L63 (Đúng)."""
    f = SimpleNamespace(size=1001, content_type="application/pdf", name="a.pdf")
    with pytest.raises(ValidationError):
        UploadView.post(_view(), _req(file_obj=f))


def test_c2_L66_true_content_type_not_allowed():
    """Phủ nhánh: L62->L65 (Sai), L66->L67 (Đúng)."""
    f = SimpleNamespace(size=10, content_type="text/html", name="a.html")
    with pytest.raises(ValidationError):
        UploadView.post(_view(), _req(file_obj=f))


def test_c2_L68_true_invalid_extension():
    """Phủ nhánh: L66->L68 (Sai), L68->L69 (Đúng)."""
    f = SimpleNamespace(size=10, content_type="application/pdf", name="a.txt")
    with pytest.raises(ValidationError):
        UploadView.post(_view(), _req(file_obj=f))


def test_c2_L73_true_validate_image_except(monkeypatch):
    """Phủ nhánh: L68->L73 (Sai), L73->L74 (Đúng), except DjangoValidationError."""
    monkeypatch.setattr(
        upload_views,
        "validate_image",
        lambda f: (_ for _ in ()).throw(DjangoValidationError("corrupt")),
    )
    f = SimpleNamespace(size=10, content_type="image/png", name="a.png")
    with pytest.raises(ValidationError):
        UploadView.post(_view(), _req(file_obj=f))


def test_c2_L73_true_validate_image_ok(monkeypatch):
    """Phủ nhánh: L73->L74 (Đúng), try thành công -> L79."""
    monkeypatch.setattr(upload_views, "validate_image", lambda f: None)
    f = SimpleNamespace(size=10, content_type="image/png", name="a.png")
    resp = UploadView.post(_view(), _req(file_obj=f))
    assert resp.status_code == 201
    assert resp.data == {"id": "file:cf-c2"}


def test_c2_L73_false_non_image_ok():
    """Phủ nhánh: L73->L79 (Sai)."""
    f = SimpleNamespace(size=10, content_type="application/pdf", name="a.pdf")
    resp = UploadView.post(_view(), _req(file_obj=f))
    assert resp.status_code == 201
    assert resp.data == {"id": "file:cf-c2"}
