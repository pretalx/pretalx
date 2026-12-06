# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-265` (`PretalxTable.as_values`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_265_PretalxTable_as_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-265-WB-01 | `START → 1 → 2 → 3 → 2 → EXIT` | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-265-WB-01 | P1 | `test_pretalx_table_export_columns_and_as_values` | records = [SimpleNamespace(pk=1, code='ABC', title='First', state='accepted', secret='x',…; table = _SampleTable(data=records); export_names = [c.name for c in table.export_columns] (+2 thiết lập) | assert export_names == ['title', 'state', 'static_col']; assert len(rows) == 3; assert rows[0][0] == 'ID' (+4 assert) | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_265_PretalxTable_as_values.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_265_PretalxTable_as_values.py
# U138 (PretalxTable.as_values) — Bộ test Hộp trắng (C2)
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


def test_pretalx_table_export_columns_and_as_values():
    records = [
        SimpleNamespace(pk=1, code="ABC", title="First", state="accepted", secret="x", static_col="s", actions="a"),
        SimpleNamespace(pk=2, code=None, title="Second", state="submitted", secret="y", static_col="s2", actions="a2"),
    ]
    table = _SampleTable(data=records)

    export_names = [c.name for c in table.export_columns]
    assert export_names == ["title", "state", "static_col"]

    rows = list(table.as_values(exclude_columns=["static_col"]))
    assert len(rows) == 3
    assert rows[0][0] == "ID"
    assert len(rows[0]) == 3
    assert rows[1] == ["ABC", "First", "accepted"]
    assert rows[2] == [2, "Second", "submitted"]

    empty_table = _SampleTable(data=[])
    assert len(list(empty_table.as_values())) == 1
```
