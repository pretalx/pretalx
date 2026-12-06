# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-278` (`OrgaTableMixin.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_278_OrgaTableMixin_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Context["table"] (từ super) | P1: có table với table.page khác None (has_other_pages() == True hoặc False); P2: không có key "table" hoặc table=None; P3: table không có thuộc tính page; P4: table.page is None | không có |
| **tham số bổ sung | P1: có hoặc không có tham số từ khóa chuyển xuống super().get_context_data(**kwargs) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-278-BB-01` | Phân hoạch | table: P1 (has_other_pages()=True); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": table, "extra": 1} với table.page khác None | mixin.get_context_data(extra=1) | context["page_obj"] is table.page, context["paginator"] is table.paginator, context["is_paginated"] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-02` | Phân hoạch | table: P2 (không có "table"); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {} | mixin.get_context_data() | Trả về {} (không có page_obj, paginator, is_paginated) | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-03` | Phân hoạch | table: P3 (table không có page); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": SimpleNamespace()} | mixin.get_context_data() | Trả về {"table": table} không có page_obj, paginator, is_paginated | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-04` | Phân hoạch | table: P4 (table.page is None); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": SimpleNamespace(page=None)} | mixin.get_context_data() | Trả về {"table": table} không có page_obj, paginator, is_paginated | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_278_OrgaTableMixin_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_278_OrgaTableMixin_get_context_data.py
"""V2-278 (OrgaTableMixin.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context["table"] (từ super), **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.test import RequestFactory

from django_tables2 import SingleTableMixin

from pretalx.common.views.generic import OrgaTableMixin

def _make_mixin():
    mixin = OrgaTableMixin()
    mixin.request = RequestFactory().get("/")
    return mixin

def test_V2_278_BB_01_paginated_table_populates_context(monkeypatch):
    page = SimpleNamespace(has_other_pages=lambda: True)
    paginator = SimpleNamespace(num_pages=3)
    table = SimpleNamespace(page=page, paginator=paginator)

    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table, **kwargs},
    )
    ctx = _make_mixin().get_context_data(extra=1)
    assert ctx["extra"] == 1
    assert ctx["page_obj"] is page
    assert ctx["paginator"] is paginator
    assert ctx["is_paginated"] is True

def test_V2_278_BB_02_no_table_in_context(monkeypatch):
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: dict(kwargs),
    )
    ctx = _make_mixin().get_context_data()
    assert "table" not in ctx
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx

def test_V2_278_BB_03_table_without_page_attr(monkeypatch):
    table = SimpleNamespace()
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table},
    )
    ctx = _make_mixin().get_context_data()
    assert ctx["table"] is table
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx

def test_V2_278_BB_04_table_with_none_page(monkeypatch):
    table = SimpleNamespace(page=None)
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table},
    )
    ctx = _make_mixin().get_context_data()
    assert ctx["table"] is table
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx
```
