"""V2-153 (CachedFile.build_absolute_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): file_field, request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.models.file import CachedFile

def _make_request():
    return SimpleNamespace(
        build_absolute_uri=lambda url: f"https://example.com{url}"
    )

class _BrokenValueErrorFile:
    @property
    def url(self):
        raise ValueError("The file attribute has no file associated with it.")

def test_v2_153_bb_01_valid_file_field_and_request():
    file_field = SimpleNamespace(url="/media/test.pdf")
    result = CachedFile.build_absolute_url(file_field, _make_request())
    assert result == "https://example.com/media/test.pdf"

def test_v2_153_bb_02_file_field_none():
    assert CachedFile.build_absolute_url(None, _make_request()) is None

def test_v2_153_bb_03_file_field_empty_string():
    assert CachedFile.build_absolute_url("", _make_request()) is None

def test_v2_153_bb_04_file_field_missing_url_attribute():
    assert CachedFile.build_absolute_url(object(), _make_request()) is None

def test_v2_153_bb_05_file_field_url_raises_value_error():
    assert CachedFile.build_absolute_url(_BrokenValueErrorFile(), _make_request()) is None

def test_v2_153_bb_06_request_is_none():
    file_field = SimpleNamespace(url="/media/test.pdf")
    assert CachedFile.build_absolute_url(file_field, None) is None
