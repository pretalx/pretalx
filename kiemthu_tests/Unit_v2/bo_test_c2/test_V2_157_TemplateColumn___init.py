import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn


def test_c2_l167_true_and_l169_true(monkeypatch):
    """Nhánh L167->L168 (Đúng) và L169->L170 (Đúng): có context_object_name và placeholder."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(
        "arg1",
        template_context={"k": "v"},
        placeholder="N/A",
        context_object_name="item",
        extra="ok",
    )

    assert col.context_object_name == "item"
    assert col.placeholder == "N/A"
    assert col.template_context == {"k": "v"}
    assert super_calls == [(("arg1",), {"extra": "ok"})]


def test_c2_l167_false_and_l169_false(monkeypatch):
    """Nhánh L167->L169 (Sai) và L169->L171 (Sai): không truyền context_object_name và placeholder=None."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(template_code="tpl")

    assert col.context_object_name == "record"
    assert col.placeholder == "&mdash;"
    assert col.template_context == {}
    assert super_calls == [((), {"template_code": "tpl"})]


def test_c2_l167_false_falsy_name_and_l169_true_empty_placeholder(monkeypatch):
    """Nhánh L167->L169 (Sai với '') và L169->L170 (Đúng với '' không phải None)."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(context_object_name="", placeholder="")

    assert col.context_object_name == "record"
    assert col.placeholder == ""
    assert col.template_context == {}
    assert super_calls == [((), {})]
