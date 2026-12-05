# U011 (TableExportForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from django.http import QueryDict
from pretalx.common.forms import exports as exports_forms
from pretalx.common.forms.exports import TableExportForm
from pretalx.common.models.exports import TableExport


pytestmark = pytest.mark.unit

def _make_column(*, visible=True, exclude_from_export=False, orderable=True, label=None):
    inner = SimpleNamespace(exclude_from_export=exclude_from_export, attrs={})
    return SimpleNamespace(
        visible=visible,
        column=inner,
        orderable=orderable,
        verbose_name=label or "Column",
    )

def _make_table(
    *,
    name="submissions",
    columns=None,
    exempt_columns=(),
    default_export_columns=None,
    current_ordering=(),
):
    if columns is None:
        columns = {
            "title": _make_column(visible=True, label="Title"),
            "state": _make_column(visible=False, label="State"),
            "code": _make_column(visible=True, label="Code"),
            "actions": _make_column(visible=True, label="Actions"),
            "internal": _make_column(
                visible=True, exclude_from_export=True, label="Internal"
            ),
        }
    resolved = []
    table = SimpleNamespace(
        name=name,
        columns=columns,
        canonical_column_names=list(columns.keys()),
        exempt_columns=set(exempt_columns) | {"actions"},
        default_export_columns=default_export_columns or ["title"],
        current_ordering=list(current_ordering),
        resolve_ordering=lambda ordering: list(ordering),
    )
    table._resolved = resolved
    return table

def _make_table_class(built_table):
    class FakeTableClass:
        @classmethod
        def base_queryset(cls, event, user):
            return SimpleNamespace(none=lambda: ["empty"])

        def __new__(cls, *args, **kwargs):
            return built_table

    return FakeTableClass

def _make_serializers():
    csv_serializer = SimpleNamespace(
        identifier="csv",
        verbose_name="CSV",
        option_fields=lambda event: {
            "delimiter": forms.ChoiceField(
                choices=[(",", "Comma"), (";", "Semicolon")],
                required=True,
            ),
            "header": forms.CharField(required=True),
        },
    )
    json_serializer = SimpleNamespace(
        identifier="json",
        verbose_name="JSON",
        option_fields=lambda event: {
            "pretty": forms.BooleanField(required=True),
        },
    )
    return {"csv": csv_serializer, "json": json_serializer}


def test_table_export_form_init_unbound_with_live_table_skips_filterset(monkeypatch):
    monkeypatch.setattr(
        exports_forms, "get_table_serializers", lambda event: _make_serializers()
    )
    filterset_calls = []
    monkeypatch.setattr(
        exports_forms,
        "build_filterset",
        lambda *args, **kwargs: filterset_calls.append((args, kwargs)) or None,
    )

    live_table = _make_table()
    instance = TableExport(
        serializer="csv",
        serializer_options={
            "delimiter": "invalid-choice",
            "header": "Custom Header",
        },
    )

    form = TableExportForm(
        event=SimpleNamespace(pk=1),
        user=SimpleNamespace(pk=None),
        table_class=_make_table_class(live_table),
        table=live_table,
        require_name=False,
        can_save=True,
        instance=instance,
    )

    assert "save" in form.fields
    assert form.fields["name"].required is True
    assert form.fields["csv_header"].initial == "Custom Header"
    assert form.fields["csv_delimiter"].initial is None
    assert form.fields["json_pretty"].initial is None
    assert form.live_table is True
    assert form.fresh_config is True
    assert form.filterset is None
    assert filterset_calls == []


def test_table_export_form_init_bound_with_built_table_and_filterset(monkeypatch):
    monkeypatch.setattr(
        exports_forms, "get_table_serializers", lambda event: _make_serializers()
    )
    fake_filterset = SimpleNamespace(data=None, apply_initials=None)
    monkeypatch.setattr(
        exports_forms, "build_filterset", lambda *args, **kwargs: fake_filterset
    )

    built_table = _make_table()
    instance = TableExport(
        serializer="",
        serializer_options={"delimiter": ";"},
    )
    data = QueryDict("serializer=json&filters=?state=accepted")

    form = TableExportForm(
        data=data,
        event=SimpleNamespace(pk=1),
        user=SimpleNamespace(pk=1, get_event_preferences=lambda e: {}),
        table_class=_make_table_class(built_table),
        table=None,
        require_name=False,
        can_save=False,
        instance=instance,
    )

    assert "save" not in form.fields
    assert form.fields["name"].required is False
    assert form.fields["serializer"].initial == "csv"
    assert form.fields["csv_delimiter"].initial == ";"
    assert form.fields["csv_delimiter"].required is False
    assert form.fields["json_pretty"].required is True
    assert form.live_table is False
    assert form.from_list_url is True
    assert form.filterset is fake_filterset
    assert fake_filterset.apply_initials is True
