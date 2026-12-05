# U274 (generate_script_tag) — Bộ test Biên & Cận biên


import pytest


from django.test import override_settings


from pretalx.common.templatetags.vite import generate_script_tag


@pytest.mark.parametrize('path, attrs, expected', [('js/app.js', {}, '<script  src="/static/js/app.js"></script>'), ('js/app.js', {'type': 'module'}, '<script type="module" src="/static/js/app.js"></script>'), ('js/app.js', {'type': 'module', 'crossorigin': 'anonymous'}, '<script type="module" crossorigin="anonymous" src="/static/js/app.js"></script>')], ids=['U274-BB-03', 'U274-BB-04', 'U274-BB-05'])
def test_generate_script_tag_static(path, attrs, expected):
    with override_settings(VITE_DEV_MODE=False, STATIC_URL="/static/"):
        assert generate_script_tag(path, attrs) == expected
