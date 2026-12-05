# U184 (TableExportForm._get_ordering) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    ("mode", "expected"),
    (
        ("bound", ["-title", "state"]),
        ("instance", ["state"]),
        ("instance_empty", []),
        ("initial", ["-state"]),
    ),
)
def test_table_export_form_get_ordering_sources(monkeypatch, mode, expected):
    monkeypatch.setattr(
        exports_forms, "get_table_serializers", lambda event: _make_serializers()
    )
    monkeypatch.setattr(exports_forms, "build_filterset", lambda *args, **kwargs: None)

    table = _make_table()
    kwargs = {
        "event": SimpleNamespace(pk=1),
        "user": SimpleNamespace(pk=None),
        "table_class": _make_table_class(table),
        "table": table,
        "instance": TableExport(),
    }

    if mode == "bound":
        kwargs["data"] = QueryDict("ordering=-title&ordering=state")
    elif mode == "instance":
        kwargs["instance"] = TableExport(pk=5, ordering=["state"])
    elif mode == "instance_empty":
        kwargs["instance"] = TableExport(pk=6, ordering=None)
    elif mode == "initial":
        kwargs["initial"] = {"ordering": ["-state"]}

    form = TableExportForm(**kwargs)
    assert form._get_ordering() == expected
