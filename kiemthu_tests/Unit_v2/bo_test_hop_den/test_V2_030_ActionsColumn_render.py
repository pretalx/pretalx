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

def test_U047_BB_01():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table())
    assert html.startswith('<div class="action-column">')
    assert '<a href="/e/1"' in html
    assert "fa-edit" in html
    assert "Edit" in html
    assert "dropdown" in html

@pytest.mark.parametrize(
    "actions, record",
    [({}, _record()), ({"edit": {}}, _record(pk=None))],
    ids=["U047-BB-02", "U047-BB-09"],
)
def test_actions_render_empty(actions, record):
    assert ActionsColumn(actions=actions).render(record, _table()) == ""

def test_U047_BB_03():
    html = ActionsColumn(actions={"edit": {}}).render(
        _record(), _table(has_update_permission=False)
    )
    assert html == '<div class="action-column"></div>'

def test_U047_BB_04(mocker):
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

def test_U047_BB_05():
    html = ActionsColumn(actions={"edit": {"condition": lambda r: False}}).render(
        _record(), _table()
    )
    assert "/e/1" not in html

def test_U047_BB_06():
    request = SimpleNamespace(get_full_path=lambda: "/orga/x?page=2", user=None)
    col = ActionsColumn(actions={"edit": {}, "delete": {}})
    html = col.render(_record(), _table(context={"request": request}))
    edit_pos = html.index("Edit", html.index("dropdown"))
    hr_pos = html.index("<hr>")
    delete_pos = html.index('href="/d/1?next=/orga/x%3Fpage%3D2"')
    assert edit_pos < hr_pos < delete_pos
    assert "Delete" in html
    assert "btn-danger" not in html

def test_U047_BB_07(mocker):
    col = ActionsColumn(actions={"send": {"as_button": False, "title": "Send"}})
    button = mocker.spy(col, "_render_button")
    html = col.render(_record(), _table())
    assert button.call_count == 0
    assert "Send" in html

def test_U047_BB_08(mocker):
    col = ActionsColumn(actions={"edit": {"in_menu": False}})
    menu = mocker.spy(col, "render_component")
    html = col.render(_record(), _table())
    assert menu.call_count == 0
    assert '<a href="/e/1"' in html

@pytest.mark.xfail(reason="NGHI LỖI: table.context=None gây AttributeError", strict=True)
def test_U047_BB_10():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table(context=None))
    assert html.startswith('<div class="action-column">')
