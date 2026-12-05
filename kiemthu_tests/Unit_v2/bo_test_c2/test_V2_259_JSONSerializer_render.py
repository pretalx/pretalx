# V2-259 (JSONSerializer.render) — Bộ test Hộp trắng (C2)
from contextlib import contextmanager
import io
import json
from types import SimpleNamespace
import pytest
from pretalx.common.tables import export as export_module
from pretalx.common.tables.export import JSONSerializer


pytestmark = pytest.mark.unit


def _stub_text_writer(monkeypatch):
    @contextmanager
    def fake_text_writer(file):
        yield file

    monkeypatch.setattr(export_module, "text_writer", fake_text_writer)


def test_V2_259_c2_zero_rows_branch(monkeypatch):
    _stub_text_writer(monkeypatch)
    out = io.StringIO()
    table = SimpleNamespace(
        export_column_names=lambda: ["col"],
        as_values=lambda: iter([["Header"]]),
    )
    fake_self = SimpleNamespace(format_value=lambda v: v)
    JSONSerializer.render(fake_self, table, out)
    assert out.getvalue() == "[]"


def test_V2_259_c2_loop_one_and_multiple_rows_branch(monkeypatch):
    _stub_text_writer(monkeypatch)
    out = io.StringIO()
    table = SimpleNamespace(
        export_column_names=lambda: ["a", "b"],
        as_values=lambda: iter([["A", "B"], [1, "x"], [2, "y"]]),
    )
    fake_self = SimpleNamespace(format_value=lambda v: f"fmt:{v}")
    JSONSerializer.render(fake_self, table, out)
    raw = out.getvalue()
    assert raw.startswith("[\n")
    assert "},\n" in raw
    assert raw.endswith("\n]")
    assert json.loads(raw) == [
        {"a": "fmt:1", "b": "fmt:x"},
        {"a": "fmt:2", "b": "fmt:y"},
    ]
