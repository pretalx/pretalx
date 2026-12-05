# V2-266 (PretalxTable.configure_export) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit


def test_V2_266_c2_ordering_true():
    applied = []
    fake = SimpleNamespace(
        for_export=False,
        default_export_columns=["default_col"],
        data=SimpleNamespace(data=[3, 1, 2]),
        _order_by=None,
        _ordering_applied=False,
        _set_columns=lambda cols: setattr(fake, "cols", cols),
        _prefetch_column_data=lambda: setattr(fake, "prefetched", True),
        _validate_ordering=lambda o: o,
        _apply_ordering=lambda data, o: applied.append(o) or sorted(data),
    )
    PretalxTable.configure_export(fake, ["col1"], ordering=("col1",))
    assert fake.for_export is True
    assert fake.cols == ["col1"]
    assert fake.prefetched is True
    assert applied == [["col1"]]
    assert fake.data.data == [1, 2, 3]
    assert fake._order_by == OrderByTuple(["col1"])
    assert fake._ordering_applied is True


def test_V2_266_c2_ordering_false():
    fake = SimpleNamespace(
        for_export=False,
        default_export_columns=["default_col"],
        data=SimpleNamespace(data=[3, 1, 2]),
        _order_by=None,
        _ordering_applied=False,
        _set_columns=lambda cols: setattr(fake, "cols", cols),
        _prefetch_column_data=lambda: setattr(fake, "prefetched", True),
        _validate_ordering=lambda o: [],
        _apply_ordering=lambda data, o: (_ for _ in ()).throw(AssertionError("not called")),
    )
    PretalxTable.configure_export(fake, None, ordering=None)
    assert fake.for_export is True
    assert fake.cols == ["default_col"]
    assert fake.prefetched is True
    assert fake.data.data == [3, 1, 2]
    assert fake._order_by is None
    assert fake._ordering_applied is False
