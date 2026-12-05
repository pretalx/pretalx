# U205 (TableExport.config) — Bộ test Phân hoạch
import pytest
from pretalx.common.models.exports import TableExport


def test_U205_BB_01():
    export = TableExport(
        table="submissions",
        columns=None,
        ordering=None,
        filters=None,
        serializer="csv",
        serializer_options=None,
    )
    assert export.config == {
        "table": "submissions",
        "columns": [],
        "ordering": [],
        "filters": {},
        "serializer": "csv",
        "serializer_options": {},
    }


def test_U205_BB_02():
    export = TableExport(
        table="submissions",
        columns=("title", "state"),
        ordering=["-title"],
        filters={"state": ["accepted"]},
        serializer="csv",
        serializer_options={"delimiter": ";"},
    )
    cfg = export.config
    assert cfg["columns"] == ["title", "state"]
    assert isinstance(cfg["columns"], list)
    assert cfg["ordering"] == ["-title"]
    assert cfg["filters"] == {"state": ["accepted"]}
    assert cfg["serializer_options"] == {"delimiter": ";"}


def test_U205_BB_03():
    export = TableExport(table="submissions", columns=["a"])
    cfg = export.config
    cfg["columns"].append("b")
    assert export.columns == ["a"]
