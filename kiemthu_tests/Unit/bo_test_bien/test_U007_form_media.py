# U007 (form_media) — Bộ test Biên
from types import SimpleNamespace
from django import forms
from django.template import Context
from pretalx.common.templatetags.form_media import form_media


def _form_cls(js):
    return type("F", (forms.Form,), {"Media": type("Media", (), {"js": [js]})})

def _pos(media, path):
    return str(media).find(path)


def test_U007_BB_09():
    media = form_media(Context({"forms": []}))
    assert media._js == [] and media._css == {}


def test_U007_BB_10():
    assert form_media(Context({}), extra_js="")._js == []
