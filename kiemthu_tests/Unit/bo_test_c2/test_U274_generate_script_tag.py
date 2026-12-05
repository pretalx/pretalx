# U274 (generate_script_tag) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.vite import generate_script_tag


pytestmark = pytest.mark.unit


def test_generate_script_tag_dev_mode(settings):
    settings.VITE_DEV_MODE = True
    settings.VITE_DEV_SERVER = "http://localhost:5173/"

    result = generate_script_tag("src/main.js", {"type": "module", "defer": ""})

    assert (
        result
        == '<script type="module" defer="" src="http://localhost:5173/src/main.js"></script>'
    )


def test_generate_script_tag_static_mode(settings):
    settings.VITE_DEV_MODE = False
    settings.STATIC_URL = "/static/"

    result = generate_script_tag("assets/app.js", {})

    assert result == '<script  src="/static/assets/app.js"></script>'
