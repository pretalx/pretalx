# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-030` (`ActionsColumn.render`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_030_ActionsColumn_render.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.actions | P1: khác rỗng; P2: rỗng | — |
| Record.pk | P1: có | P2: None/không có |
| Quyền | P1: table.has_update_permission=True; P2: =False; P3: table không có thuộc tính -> user.has_perm | — |
| Condition | P1: None; P2: callable trả True; P3: trả False | — |
| Destructive | P1: False; P2: True | — |
| As_button / in_menu | P1: mặc định True; P2: as_button=False; P3: in_menu=False | — |
| Table.context | P1: dict có request; P2: không có thuộc tính context | P3: context=None |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-030-BB-01` | Phân hoạch | self.actions: P1; record.pk: P1; quyền: P1; condition: P1; destructive: P1; as_button / in_menu: P1; table.context: P1 | actions={'edit':{}}, table.has_update_permission=True, record.urls.edit='/e/1' | column.render(record, table) | html bắt đầu '<div class="action-column">' chứa <a href="/e/1" ...fa-edit...> và dropdown menu có mục 'Edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-02` | Phân hoạch | self.actions: P2 | ActionsColumn(actions={}) | record pk=1 | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-03` | Phân hoạch | quyền: P2 | table.has_update_permission=False | actions={'edit':{}} | '<div class="action-column"></div>' (không nút, không menu) | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-04` | Phân hoạch | quyền: P3; condition: P2; table.context: P2 | table không có thuộc tính has_update_permission và không có context; table.user.has_perm('update', record)=True; record.pk=1, record.urls.edit='/e/1' | actions={'edit':{'permission':'update','condition': lambda r: True,'title':'Edit','icon':'edit','url':'urls.edit'}} | action được hiển thị: html '<div class="action-column">' chứa nút <a href="/e/1" ...fa-edit...> và mục menu 'Edit' (request=None, user lấy từ table.user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-05` | Phân hoạch | condition: P3 | action {'condition': lambda r: False} | column.render(record, table) | action bị ẩn | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-06` | Phân hoạch | destructive: P2 | actions={'edit':{},'delete':{}}, đủ quyền, có request path '/orga/x?page=2' | column.render(record, table) | menu có mục Edit, '<hr>', rồi mục Delete danger với href '/d/1?next=/orga/x%3Fpage%3D2'; không có nút delete ngoài menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-07` | Phân hoạch | as_button / in_menu: P2 | action {'as_button':False,'title':'Send'} | column.render(record, table) | không có nút, chỉ mục menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-08` | Phân hoạch | as_button / in_menu: P3 | action {'in_menu':False} | column.render(record, table) | chỉ có nút, không có dropdown menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-09` | Phân hoạch | record.pk: P2 | actions={'edit':{}} | record chưa lưu (pk=None) | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-10` | Phân hoạch | table.context: P3 | table.context=None | actions hợp lệ | kỳ vọng xử lý như không có request; thực tế AttributeError ('NoneType'.get) [NGHI LỖI] | Fail (NGHI LỖI: table.context=None gây AttributeError) | **Fail** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_030_ActionsColumn_render.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_030_ActionsColumn_render.py
"""V2-030 (ActionsColumn.render) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.actions, record.pk, quyền, condition, destructive, as_button / in_menu, table.context
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt

from decimal import Decimal

from types import SimpleNamespace

from zoneinfo import ZoneInfo

import pytest

from django.db.models import F

from django.db.models.functions import Lower, Upper

from django.template import Context

from pretalx.common.tables.columns import (
    ActionsColumn,
    ColourColumn,
    QuestionColumn,
    SortableColumn,
    TemplateColumn,
)

from pretalx.person.models import User

from pretalx.submission.models import Review, Submission

def _order(col):
    return tuple(str(o) for o in col.order_by) if col.order_by else ()

LOWER_TITLE = Lower("title")

NESTED = Lower(Upper("title"))

class _Track:
    color = "#f00"

    def __str__(self):
        return "Web"

BOUND = SimpleNamespace(default=None)

ROW = SimpleNamespace(row_counter=0)

def _record(pk=1):
    urls = SimpleNamespace(edit="/e/1", delete="/d/1", send="/s/1")
    return SimpleNamespace(pk=pk, urls=urls)

def _table(**kwargs):
    kwargs.setdefault("has_update_permission", True)
    kwargs.setdefault("has_delete_permission", True)
    kwargs.setdefault("context", {})
    return SimpleNamespace(**kwargs)

def _answer(variant, **kwargs):
    kwargs.setdefault("answer", None)
    kwargs.setdefault("answer_string", "")
    return SimpleNamespace(question=SimpleNamespace(variant=variant), **kwargs)

def _value(answer, event=None):
    table = SimpleNamespace(get_answer_for_question=lambda r, q: answer, event=event)
    return QuestionColumn(question=SimpleNamespace(id=1)).value(object(), table)

def test_V2_030_BB_01():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table())
    assert html.startswith('<div class="action-column">')
    assert '<a href="/e/1"' in html
    assert "fa-edit" in html
    assert "Edit" in html
    assert "dropdown" in html

@pytest.mark.parametrize(
    "actions, record",
    [({}, _record()), ({"edit": {}}, _record(pk=None))],
    ids=["V2-030-BB-02", "V2-030-BB-09"],
)
def test_actions_render_empty(actions, record):
    assert ActionsColumn(actions=actions).render(record, _table()) == ""

def test_V2_030_BB_03():
    html = ActionsColumn(actions={"edit": {}}).render(
        _record(), _table(has_update_permission=False)
    )
    assert html == '<div class="action-column"></div>'

def test_V2_030_BB_04(mocker):
    user = mocker.Mock()
    user.has_perm.return_value = True
    table = SimpleNamespace(user=user)
    action = {
        "permission": "update",
        "condition": lambda r: True,
        "title": "Edit",
        "icon": "edit",
        "url": "urls.edit",
    }
    record = _record()
    html = ActionsColumn(actions={"edit": action}).render(record, table)
    assert html.startswith('<div class="action-column">')
    assert '<a href="/e/1"' in html
    assert "fa-edit" in html
    assert "Edit" in html
    user.has_perm.assert_called_with("update", record)

def test_V2_030_BB_05():
    html = ActionsColumn(actions={"edit": {"condition": lambda r: False}}).render(
        _record(), _table()
    )
    assert "/e/1" not in html

def test_V2_030_BB_06():
    request = SimpleNamespace(get_full_path=lambda: "/orga/x?page=2", user=None)
    col = ActionsColumn(actions={"edit": {}, "delete": {}})
    html = col.render(_record(), _table(context={"request": request}))
    edit_pos = html.index("Edit", html.index("dropdown"))
    hr_pos = html.index("<hr>")
    delete_pos = html.index('href="/d/1?next=/orga/x%3Fpage%3D2"')
    assert edit_pos < hr_pos < delete_pos
    assert "Delete" in html
    assert "btn-danger" not in html

def test_V2_030_BB_07(mocker):
    col = ActionsColumn(actions={"send": {"as_button": False, "title": "Send"}})
    button = mocker.spy(col, "_render_button")
    html = col.render(_record(), _table())
    assert button.call_count == 0
    assert "Send" in html

def test_V2_030_BB_08(mocker):
    col = ActionsColumn(actions={"edit": {"in_menu": False}})
    menu = mocker.spy(col, "render_component")
    html = col.render(_record(), _table())
    assert menu.call_count == 0
    assert '<a href="/e/1"' in html

# NGHI LỖI: table.context=None gây AttributeError
def test_V2_030_BB_10():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table(context=None))
    assert html.startswith('<div class="action-column">')
```
