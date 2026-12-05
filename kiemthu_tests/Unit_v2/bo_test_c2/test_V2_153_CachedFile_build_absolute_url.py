from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.models.file import CachedFile


class _ValueErrorFileField:
    @property
    def url(self):
        raise ValueError("no file")


def test_c2_l61_true_falsy_file_field():
    """Nhánh L61->L62 (Đúng): file_field falsy trả về None."""
    req = MagicMock()
    assert CachedFile.build_absolute_url(None, req) is None
    req.build_absolute_uri.assert_not_called()


def test_c2_l65_except_attribute_error():
    """Nhánh L61->L63 (Sai) và L65-L66 (AttributeError): trả về None."""
    req = MagicMock()
    assert CachedFile.build_absolute_url(object(), req) is None
    req.build_absolute_uri.assert_not_called()


def test_c2_l65_except_value_error():
    """Nhánh L61->L63 (Sai) và L65-L66 (ValueError): trả về None."""
    req = MagicMock()
    assert CachedFile.build_absolute_url(_ValueErrorFileField(), req) is None
    req.build_absolute_uri.assert_not_called()


def test_c2_l67_true_request_is_none():
    """Nhánh L61->L63 (Sai) và L67->L68 (Đúng): request là None trả về None."""
    file_field = SimpleNamespace(url="/media/a.png")
    assert CachedFile.build_absolute_url(file_field, None) is None


def test_c2_l67_false_returns_absolute_uri():
    """Nhánh L61->L63 (Sai) và L67->L69 (Sai): gọi request.build_absolute_uri(url)."""
    file_field = SimpleNamespace(url="/media/a.png")
    req = MagicMock()
    req.build_absolute_uri.return_value = "https://pretalx.test/media/a.png"

    result = CachedFile.build_absolute_url(file_field, req)

    assert result == "https://pretalx.test/media/a.png"
    req.build_absolute_uri.assert_called_once_with("/media/a.png")
