# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-160` (`filters_to_querydict`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_160_filters_to_querydict.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử của giá trị danh sách trong filters | Số lượng phần tử (bước nhảy 1) | 2 phần tử | 0 (rỗng, không thể < 0), 1 (1 phần tử), 2 (2 phần tử) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc đầu vào (filters) | P1: None → QueryDict rỗng sửa được; P2: từ điển rỗng {} → QueryDict rỗng; P3: từ điển có giá trị đơn (chuỗi hoặc số) → lưu chuỗi đơn; P4: từ điển có giá trị danh sách hoặc tuple → gọi setlist với từng phần tử dạng chuỗi | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-160-BB-01` | Phân hoạch | filters: P1 | - | None | QueryDict rỗng, mutable (_mutable=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-02` | Phân hoạch | filters: P2 | - | {} | QueryDict rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-03` | Phân hoạch | filters: P3 | - | {'q':'x','n':5} | q='x', n='5' | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-04` | Phân hoạch | filters: P4 | - | {'state':['a','b']} | getlist('state')=['a','b'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-05` | Biên | list: 0 | - | {'state':[]} | 'state' trong QueryDict với getlist=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-06` | Cận biên | list: 1 | - | {'state':['a']} | getlist('state')=['a'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-160-BB-07` | Cận biên | list: 2 (tuple) | - | {'state':(1,2)} | getlist('state')=['1','2'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_160_filters_to_querydict.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_160_filters_to_querydict.py
"""V2-160 (filters_to_querydict) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): filters
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import io
from decimal import Decimal
from types import SimpleNamespace
import pytest
from django.utils import timezone
from i18nfield.strings import LazyI18nString
from xlsxwriter.worksheet import Worksheet
from xlsxwriter.workbook import Workbook
from pretalx.common.tables.export import (
    CSVSerializer,
    ExportError,
    JSONSerializer,
    XLSXSerializer,
    filters_to_querydict,
    render_export,
)
from tests.factories import EventFactory, SubmissionFactory, UserFactory
from tests.utils import make_orga_user

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

UTC = dt.UTC

def _event(locales=("en",)):
    names = {"en": "English", "de": "Deutsch"}
    return SimpleNamespace(
        locales=list(locales),
        locale="en",
        named_locales=[(code, names[code]) for code in locales],
    )

def _csv(**options):
    return CSVSerializer(_event(), options=options or None)

def _xlsx(**options):
    return XLSXSerializer(_event(), options=options or None)

@pytest.fixture
def xlsx_spies(mocker):
    names = (
        "write_string",
        "write_url",
        "write_boolean",
        "write_datetime",
        "write_number",
        "autofilter",
        "freeze_panes",
        "set_column_pixels",
    )
    spies = {name: mocker.spy(Worksheet, name) for name in names}
    spies["add_worksheet"] = mocker.spy(Workbook, "add_worksheet")
    spies["set_properties"] = mocker.spy(Workbook, "set_properties")
    return spies

def _render(rows, export_name="Sessions"):
    table = SimpleNamespace(export_name=export_name, as_values=lambda: iter(rows))
    file = io.BytesIO()
    XLSXSerializer(_event()).render(table, file=file)
    return file

def _cell_calls(spy, row, col):
    return [c for c in spy.call_args_list if c.args[1:3] == (row, col)]

def _sheet_name(spies):
    return spies["add_worksheet"].spy_return.name

@pytest.fixture
def export_event():
    event = EventFactory(timezone="Europe/Berlin")
    SubmissionFactory(event=event, title="Talk")
    return event

def _config(**kwargs):
    return {"serializer": "csv", "table": "SubmissionTable", "columns": ["title"], **kwargs}

def test_V2_160_BB_01():
    data = filters_to_querydict(None)
    assert len(data) == 0
    assert data._mutable is True

@pytest.mark.parametrize('filters, key, expected', [({}, None, None), ({'state': ['a', 'b']}, 'state', ['a', 'b'])], ids=['V2-160-BB-02', 'V2-160-BB-04'])
def test_filters_to_querydict_lists(filters, key, expected):
    data = filters_to_querydict(filters)
    if key is None:
        assert len(data) == 0
    else:
        assert key in data
        assert data.getlist(key) == expected

def test_V2_160_BB_03():
    data = filters_to_querydict({"q": "x", "n": 5})
    assert data["q"] == "x"
    assert data["n"] == "5"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('filters, key, expected', [({'state': []}, 'state', []), ({'state': ['a']}, 'state', ['a']), ({'state': (1, 2)}, 'state', ['1', '2'])], ids=['V2-160-BB-05', 'V2-160-BB-06', 'V2-160-BB-07'])
def test_filters_to_querydict_lists_bva(filters, key, expected):
    data = filters_to_querydict(filters)
    if key is None:
        assert len(data) == 0
    else:
        assert key in data
        assert data.getlist(key) == expected
```
