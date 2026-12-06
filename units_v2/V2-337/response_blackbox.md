# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-337` (`TableExportView.export_table_class`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_337_TableExportView_export_table_class.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: tồn tại (truthy, có table_class); P2: None (falsy) | không có |
| Self.request.GET.get("table") (khi self.object là None) | P1: có tên bảng (str, vd "submissions"); P2: vắng mặt (None) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-337-BB-01` | Phân hoạch | self.object: P1 | view.object = SimpleNamespace(table_class=MyTable) | view.export_table_class | Trả về MyTable, không gọi get_exportable_table | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-02` | Phân hoạch | self.object: P2; GET["table"]: P1 | view.object = None, request.GET = {"table": "submissions"}, stub get_exportable_table trả SubTable | view.export_table_class | Gọi get_exportable_table(request.event, "submissions") và trả về SubTable | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-03` | Phân hoạch | self.object: P2; GET["table"]: P2 | view.object = None, request.GET = {}, stub get_exportable_table trả None | view.export_table_class | Gọi get_exportable_table(request.event, None) và trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_337_TableExportView_export_table_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_337_TableExportView_export_table_class.py
"""V2-337 (TableExportView.export_table_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, self.request.GET.get("table") (khi self.object là None)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views

from pretalx.orga.views.exports import TableExportView

pytestmark = pytest.mark.unit

def test_v2_337_bb_01_object_present(monkeypatch):
    """V2-337-BB-01: self.object tồn tại -> trả về self.object.table_class."""
    my_table = object()
    view = TableExportView()
    view.object = SimpleNamespace(table_class=my_table)
    view.request = SimpleNamespace(event=SimpleNamespace(), GET={})
    get_table_mock = MagicMock()
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is my_table
    get_table_mock.assert_not_called()

def test_v2_337_bb_02_object_none_with_table_param(monkeypatch):
    """V2-337-BB-02: self.object là None, GET['table'] = 'submissions' -> gọi get_exportable_table."""
    sub_table = object()
    event = SimpleNamespace(slug="ev")
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=event, GET={"table": "submissions"})
    get_table_mock = MagicMock(return_value=sub_table)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is sub_table
    get_table_mock.assert_called_once_with(event, "submissions")

def test_v2_337_bb_03_object_none_without_table_param(monkeypatch):
    """V2-337-BB-03: self.object là None, GET không có 'table' -> gọi get_exportable_table(event, None)."""
    event = SimpleNamespace(slug="ev")
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=event, GET={})
    get_table_mock = MagicMock(return_value=None)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is None
    get_table_mock.assert_called_once_with(event, None)
```
