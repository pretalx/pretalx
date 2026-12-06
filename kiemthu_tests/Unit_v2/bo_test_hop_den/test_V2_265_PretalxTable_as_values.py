"""V2-265 (PretalxTable.as_values) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số dòng
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exclude_columns, Input [self, exclude_columns] → record.code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import django_tables2 as tables
from pretalx.common.tables.table import PretalxTable
from pretalx.submission.models import Submission


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _Table(PretalxTable):
    default_columns = ("title",)
    pk = tables.Column(orderable=False, empty_values=())
    title = tables.Column(verbose_name="Title")
    state = tables.Column(verbose_name="State")
    actions = tables.Column(orderable=False, empty_values=())

    class Meta:
        model = Submission
        fields = ()


def _t(data=(), extra=None, cls=_Table, **kwargs):
    kwargs.setdefault("has_update_permission", False)
    kwargs.setdefault("has_delete_permission", False)
    return cls(
        data=list(data) if isinstance(data, tuple) else data,
        extra_columns=extra or [],
        **kwargs,
    )


def _rec(pk, title, state="submitted", code=None):
    return SimpleNamespace(pk=pk, title=title, state=state, code=code)


def _str_rows(rows):
    return [[str(v) if not isinstance(v, int) else v for v in row] for row in rows]


def test_V2_265_BB_01():
    data = [_rec(i, f"T{i}", code=f"A{i}") for i in (1, 2, 3)]
    rows = _str_rows(_t(data).as_values())
    assert rows == [
        ["ID", "Title", "State"],
        *[[f"A{i}", f"T{i}", "submitted"] for i in (1, 2, 3)],
    ]


def test_V2_265_BB_02():
    rows = _str_rows(_t([_rec(9, "T")]).as_values(exclude_columns=["state"]))
    assert rows == [["ID", "Title"], [9, "T"]]


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_265_BB_03():
    assert _str_rows(_t([]).as_values()) == [["ID", "Title", "State"]]


def test_V2_265_BB_04():
    sub = _rec(1, "T", state="submitted", code="ABC")
    rows = _str_rows(_t([sub]).as_values())
    assert rows == [["ID", "Title", "State"], ["ABC", "T", sub.state]]
