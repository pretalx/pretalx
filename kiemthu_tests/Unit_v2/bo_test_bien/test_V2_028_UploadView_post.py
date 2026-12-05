"""V2-028 (UploadView.post) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `file_obj.size` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-028 (UploadView.post) — Bộ test Biên & Cận biên
from types import SimpleNamespace

import pytest
from rest_framework.exceptions import ValidationError

from pretalx.api.views import upload as upload_views
from pretalx.api.views.upload import UploadView

pytestmark = pytest.mark.unit


class _FakeCachedFile:
    def __init__(self, pk="cf-1"):
        self.pk = pk
        self.file = SimpleNamespace(save=lambda name, obj, save=False: None)

    def save(self, update_fields=None):
        pass


@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(upload_views.settings, "FILE_UPLOAD_DEFAULT_LIMIT", 1000, raising=False)
    monkeypatch.setattr(upload_views.SizeFileInput, "get_size_warning", staticmethod(lambda: "Too large"))
    monkeypatch.setattr(
        upload_views.CachedFile,
        "objects",
        SimpleNamespace(create=lambda **kw: _FakeCachedFile("cf-1")),
    )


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
