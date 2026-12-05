# U205 (TableExport.config) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.models.exports import TableExport


pytestmark = pytest.mark.unit


def test_table_export_config_returns_copied_populated_fields():
    instance = SimpleNamespace(
        table="submissions",
        columns=("code", "title"),
        ordering=("-created",),
        filters={"state": "accepted"},
        serializer="csv",
        serializer_options={"delimiter": ";"},
    )

    result = TableExport.config.fget(instance)

    assert result == {
        "table": "submissions",
        "columns": ["code", "title"],
        "ordering": ["-created"],
        "filters": {"state": "accepted"},
        "serializer": "csv",
        "serializer_options": {"delimiter": ";"},
    }
    assert result["filters"] is not instance.filters
    assert result["serializer_options"] is not instance.serializer_options


def test_table_export_config_defaults_falsy_collections():
    instance = SimpleNamespace(
        table="speakers",
        columns=None,
        ordering=None,
        filters=None,
        serializer=None,
        serializer_options=None,
    )

    assert TableExport.config.fget(instance) == {
        "table": "speakers",
        "columns": [],
        "ordering": [],
        "filters": {},
        "serializer": None,
        "serializer_options": {},
    }
