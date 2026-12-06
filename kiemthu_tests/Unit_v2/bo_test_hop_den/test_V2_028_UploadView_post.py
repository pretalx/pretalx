"""V2-028 (UploadView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): file_obj.size
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.auth.has_any_write_permission(), request.data['file'], file_obj.content_type, file_obj.name, nội dung ảnh
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.exceptions import PermissionDenied, ValidationError
from pretalx.api.views import upload as upload_views
from pretalx.api.views.upload import UploadView
from rest_framework.exceptions import ValidationError

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _call(size):
    view = SimpleNamespace(allowed_types={"application/pdf": (".pdf",)})
    f = SimpleNamespace(size=size, content_type="application/pdf", name="a.pdf")
    req = SimpleNamespace(
        auth=SimpleNamespace(has_any_write_permission=lambda: True, token="t"),
        data={"file": f},
    )
    return UploadView.post(view, req)

def test_V2_028_BB_09_size_limit_minus_1():
    resp = _call(999)
    assert resp.status_code == 201

def test_V2_028_BB_10_size_equal_limit():
    resp = _call(1000)
    assert resp.status_code == 201

def test_V2_028_BB_11_size_limit_plus_1():
    with pytest.raises(ValidationError):
        _call(1001)


def test_V2_028_BB_12_size_zero():
    resp = _call(0)
    assert resp.status_code == 201


def test_V2_028_BB_13_size_one():
    resp = _call(1)
    assert resp.status_code == 201
