from types import SimpleNamespace

from django import forms
from django.template import Context

from pretalx.common.templatetags.form_media import form_media


def _form_cls(js):
    return type("F", (forms.Form,), {"Media": type("Media", (), {"js": [js]})})


def _pos(media, path):
    return str(media).find(path)


def test_U007_BB_01():
    ctx = Context({"form": _form_cls("a.js")()})
    media = form_media(ctx)
    assert -1 < _pos(media, "common/js/forms/base.js") < _pos(media, "a.js")
    assert ctx["__form_media_only_once"] is True


def test_U007_BB_02():
    fs = forms.formset_factory(_form_cls("f.js"), extra=1)()
    ctx = Context({"formset": fs, "filterset": object()})
    out = str(form_media(ctx, always_base=True, table_media=True, extra_js="x.js"))
    for path in ("common/js/forms/base.js", "orga/js/forms/formsets.js", "f.js", "orga/js/ui/filters.js"):
        assert path in out
    assert 'src="/static/x.js" defer' in out or ('x.js' in out and "defer" in out)
    assert "orga/js/ui/tables.js" not in out


def test_U007_BB_03():
    fs = forms.formset_factory(_form_cls("e.js"), extra=0)()
    out = str(form_media(Context({"formset": fs})))
    assert "orga/js/forms/formsets.js" in out
    assert "e.js" in out


def test_U007_BB_04():
    out = str(form_media(Context({"media": forms.Media(js=["m.js"])})))
    assert "m.js" in out
    assert "common/js/forms/base.js" in out


def test_U007_BB_05():
    ctx = Context({"extra_forms": [_form_cls("a.js")(), _form_cls("b.js")()]})
    out = str(form_media(ctx))
    assert "a.js" in out and "b.js" in out


def test_U007_BB_06():
    ctx = Context({"forms": [_form_cls("a.js")(), _form_cls("b.js")()]})
    out = str(form_media(ctx))
    assert "a.js" in out and "b.js" not in out


def test_U007_BB_07():
    table = SimpleNamespace(
        filterset=object(),
        configuration_form=SimpleNamespace(media=forms.Media(js=["c.js"])),
        exportable=True,
        export_form=SimpleNamespace(
            media=forms.Media(js=["exp.js"]),
            columns_form=SimpleNamespace(media=forms.Media(js=["col.js"])),
        ),
    )
    out = str(form_media(Context({"names": ["a", "b"], "table": table}), table_media=True))
    for path in ("orga/js/ui/filters.js", "orga/js/ui/tables.js", "c.js", "exp.js", "col.js"):
        assert path in out


def test_U007_BB_08():
    assert form_media(Context({"__form_media_only_once": True})) == ""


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
