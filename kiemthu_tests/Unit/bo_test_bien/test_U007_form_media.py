# U007 (form_media) — Bộ test Biên & Cận biên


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


def test_U007_BB_11():
    out = str(form_media(Context({"forms": [_form_cls("a.js")()]})))
    assert "common/js/forms/base.js" in out and "a.js" in out


def test_U007_BB_12():
    assert form_media(Context({}), extra_css="x.css")._css == {"all": ["x.css"]}


def test_U007_BB_13():
    media = form_media(Context({}), extra_js="a.js,b.js")
    assert len(media._js) == 2
    out = str(media)
    assert out.index("a.js") < out.index("b.js")
    assert out.count("defer") == 2
