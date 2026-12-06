# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-032` (`PretalxTable.configure`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/table.py` (dòng 530–578)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_032_PretalxTable_configure.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-032-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → EXIT ; START → 1 → 3 → 4 → 10 → 12 → 14 → EXIT ; START → 1 → 2 → 4 → 5 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 9 → 10 → 11 → 12 → 13 → 14 → EXIT` | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-032-WB-01 | P1 | `test_pretalx_table_configure_branches` | rf = RequestFactory(); table = _SampleTable(data=_DummyQuerySet()); req1 = rf.get('/table/') (+19 thiết lập) | assert table.configure(req1) is None; assert table.columns['title'].visible is True; assert table.columns['state'].visible is True (+12 assert) | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_032_PretalxTable_configure.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_032_PretalxTable_configure.py
# U093 (PretalxTable.configure) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import django_tables2 as tables
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.test import RequestFactory
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.columns import QuestionColumn
from pretalx.common.tables.table import PretalxTable, QuestionColumnMixin
from pretalx.submission.models import Answer


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items=None, order_by=None):
        self.items = list(items or [])
        self.ordered_by = []
        if order_by is not None:
            self.query = SimpleNamespace(order_by=order_by)

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, item):
        return self.items[item]

    def order_by(self, *fields):
        self.ordered_by.append(fields)
        return self

class _DummyAnswerQuery:
    def __init__(self, answers):
        self._answers = answers
        self.select_related_args = None
        self.prefetch_related_args = None

    def select_related(self, *args):
        self.select_related_args = args
        return self

    def prefetch_related(self, *args):
        self.prefetch_related_args = args
        return self._answers

class _SampleTable(PretalxTable):
    pk = tables.Column()
    code = tables.Column()
    title = tables.Column()
    state = tables.Column()
    secret = tables.Column(exclude_from_export=True)
    static_col = tables.Column(orderable=False)
    actions = tables.Column(orderable=False)

    default_columns = ("title", "state")

class _NoSpecialColumnsTable(PretalxTable):
    title = tables.Column()
    export_col = tables.Column(visible=False)
    default_columns = ("title",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.columns["export_col"].column.export_only = True

class _QuestionTable(QuestionColumnMixin, PretalxTable):
    title = tables.Column()
    default_columns = ("title",)

class _DummyPreferences:
    def __init__(self, initial=None):
        self.data = dict(initial or {})
        self.set_calls = []

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value, commit=False):
        self.data[key] = value
        self.set_calls.append((key, value, commit))


def test_pretalx_table_configure_branches():
    rf = RequestFactory()

    # Unauthenticated, no print header, no ordering
    table = _SampleTable(data=_DummyQuerySet())
    req1 = rf.get("/table/")
    req1.user = SimpleNamespace(is_authenticated=False)
    assert table.configure(req1) is None
    assert table.columns["title"].visible is True
    assert table.columns["state"].visible is True
    assert table._ordering_applied is False

    # Authenticated, print header override, new valid ordering saved and applied
    prefs = _DummyPreferences(
        {
            f"tables.{table.name}.columns": ["state"],
            f"tables.{table.name}.page_size": 50,
            f"tables.{table.name}.ordering": ["state", "code"],
        }
    )
    user = SimpleNamespace(
        is_authenticated=True,
        get_event_preferences=lambda ev: prefs,
    )
    qs = _DummyQuerySet()
    table2 = _SampleTable(data=[], event=SimpleNamespace(pk=1), user=user, has_update_permission=False, has_delete_permission=False)
    table2.data.data = qs
    req2 = rf.get(
        "/table/",
        {"print": ["title", "missing"], "sort": ["-title"]},
        HTTP_HX_PRETALX_PRINT="true",
    )
    req2.user = user
    assert table2.configure(req2) == 50
    assert table2.columns["title"].visible is True
    assert table2.columns["state"].visible is False
    assert table2._ordering_applied is True
    assert tuple(table2.order_by) == ("-title", "code")
    assert qs.ordered_by == [("-title", "code", "pk")]
    assert prefs.set_calls == [(f"tables.{table2.name}.ordering", ["-title", "code"], True)]

    # Authenticated, invalid new ordering does not save; no new ordering falls back to saved ordering
    prefs2 = _DummyPreferences({f"tables.{table2.name}.ordering": ["state"]})
    user2 = SimpleNamespace(is_authenticated=True, get_event_preferences=lambda ev: prefs2)

    table3 = _SampleTable(data=_DummyQuerySet(), event=SimpleNamespace(pk=1), user=user2, has_update_permission=False, has_delete_permission=False)
    req3 = rf.get("/table/", {"sort": ["static_col"]})
    req3.user = user2
    table3.configure(req3)
    assert prefs2.set_calls == []
    assert table3._ordering_applied is False

    table4 = _SampleTable(data=[], event=SimpleNamespace(pk=1), user=user2, has_update_permission=False, has_delete_permission=False)
    table4.data.data = _DummyQuerySet()
    req4 = rf.get("/table/")
    req4.user = user2
    table4.configure(req4)
    assert table4._ordering_applied is True
    assert tuple(table4.order_by) == ("state",)
```
