# V2-051 (validate_image) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from PIL import Image
from pretalx.common import image as image_module
from pretalx.common.image import validate_image

pytestmark = pytest.mark.unit


def test_c2_f_is_none():
    # L43->L44 (True)
    assert validate_image(None) is None


def test_c2_temporary_file_path_with_seek(monkeypatch):
    # L43->L46 (F), L46->L47 (T), L72->L73 (T)
    seeks = []
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(
        temporary_file_path=lambda: "/tmp/x.png",
        seek=lambda pos: seeks.append(pos),
    )
    validate_image(f)
    assert seeks == [0]


def test_c2_read_with_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L49 (T), L49->L50 (T), L72->L73 (T)
    seeks = []
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(read=lambda: b"abc", seek=lambda pos: seeks.append(pos))
    validate_image(f)
    assert seeks == [0, 0]


def test_c2_read_without_callable_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L49 (T), L49->L51 (F), L72->exit (F)
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    f = SimpleNamespace(read=lambda: b"abc", seek="not_callable")
    validate_image(f)


def test_c2_dict_content_no_seek(monkeypatch):
    # L43->L46 (F), L46->L48 (F), L48->L53 (F), L72->exit (F)
    monkeypatch.setattr(
        image_module, "_open_image", lambda f: SimpleNamespace(verify=lambda: None)
    )
    validate_image({"content": b"xyz"})


def test_c2_decompression_bomb_warning(monkeypatch):
    # L60 except (DecompressionBombError, DecompressionBombWarning)
    def _warn(_f):
        raise Image.DecompressionBombWarning("warn")

    monkeypatch.setattr(image_module, "_open_image", _warn)
    with pytest.raises(ValidationError, match="very large number of pixels"):
        validate_image({"content": b"x"})


def test_c2_generic_exception_on_verify(monkeypatch):
    # L66 except Exception
    monkeypatch.setattr(
        image_module,
        "_open_image",
        lambda _f: SimpleNamespace(verify=lambda: (_ for _ in ()).throw(ValueError("bad"))),
    )
    with pytest.raises(ValidationError, match="Upload a valid image"):
        validate_image({"content": b"x"})
