# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-028` (`UploadView.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **8 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-028-WB-01 | `START → 1 → 2 → EXIT` | L57→L58 (Đúng) |
| P2 | V2-028-WB-02 | `START → 1 → 3 → 4 → EXIT` | L57→L59 (Sai); L60→L61 (Đúng) |
| P3 | V2-028-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) |
| P4 | V2-028-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) |
| P5 | V2-028-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) |
| P6 | V2-028-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 13 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) |
| P7 | V2-028-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 14 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) |
| P8 | V2-028-WB-08 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 14 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-028-WB-01 | P1 | `test_c2_L57_true_permission_denied` | UploadView.post(_view(), _req(can_write=False)) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | L57→L58 (Đúng) | Pass |
| V2-028-WB-02 | P2 | `test_c2_L60_true_no_file` | UploadView.post(_view(), _req(file_obj=None)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L61 (Đúng) | Pass |
| V2-028-WB-03 | P3 | `test_c2_L62_true_size_exceeded` | f = SimpleNamespace(size=1001, content_type='application/pdf', name='a.pdf'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) | Pass |
| V2-028-WB-04 | P4 | `test_c2_L66_true_content_type_not_allowed` | f = SimpleNamespace(size=10, content_type='text/html', name='a.html'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) | Pass |
| V2-028-WB-05 | P5 | `test_c2_L68_true_invalid_extension` | f = SimpleNamespace(size=10, content_type='application/pdf', name='a.txt'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) | Pass |
| V2-028-WB-06 | P6 | `test_c2_L73_true_validate_image_except` | f = SimpleNamespace(size=10, content_type='image/png', name='a.png'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-028-WB-07 | P7 | `test_c2_L73_true_validate_image_ok` | f = SimpleNamespace(size=10, content_type='image/png', name='a.png'); resp = UploadView.post(_view(), _req(file_obj=f)) | assert resp.status_code == 201; assert resp.data == {'id': 'file:cf-c2'} | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-028-WB-08 | P8 | `test_c2_L73_false_non_image_ok` | f = SimpleNamespace(size=10, content_type='application/pdf', name='a.pdf'); resp = UploadView.post(_view(), _req(file_obj=f)) | assert resp.status_code == 201; assert resp.data == {'id': 'file:cf-c2'} | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py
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
```
