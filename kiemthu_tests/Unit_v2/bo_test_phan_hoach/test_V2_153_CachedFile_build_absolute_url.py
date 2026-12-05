"""V2-153 (CachedFile.build_absolute_url) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `file_field`, `request` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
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
