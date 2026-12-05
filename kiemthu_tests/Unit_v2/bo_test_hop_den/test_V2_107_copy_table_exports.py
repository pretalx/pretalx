"""V2-107 (copy_table_exports) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Danh sách TableExport của source, Danh sách `TableExport` của `source`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): other (slug sự kiện nguồn), `other` (slug sự kiện nguồn)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_export(pk=1, columns=None, ordering=None, filters=None):
    saved = []
    exp = SimpleNamespace(
        pk=pk,
        event=None,
        columns=columns,
        ordering=ordering,
        filters=filters,
        saved=saved,
    )
    exp.save = lambda: saved.append((exp.pk, exp.event))
    return exp

def _stub_orm(monkeypatch, source_event, exports_list):
    calls = {"event_filter": [], "export_filter": []}

    class _FakeEventMgr:
        def filter(self, **kw):
            calls["event_filter"].append(kw)
            return SimpleNamespace(first=lambda: source_event)

    class _FakeExportMgr:
        def filter(self, **kw):
            calls["export_filter"].append(kw)
            return list(exports_list)

    monkeypatch.setattr(Event, "objects", _FakeEventMgr())
    monkeypatch.setattr(TableExport, "objects", _FakeExportMgr())
    return calls

def test_V2_107_BB_01_missing_source_event_returns_early(monkeypatch):
    calls = _stub_orm(monkeypatch, None, [])
    opt_called = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: opt_called.append(qm) or {})

    result = receivers.copy_table_exports(
        sender=SimpleNamespace(slug="dst"),
        other="missing",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert result is None
    assert calls["event_filter"] == [{"slug__iexact": "missing"}]
    assert calls["export_filter"] == []
    assert opt_called == []

def test_V2_107_BB_02_source_without_exports_returns_early(monkeypatch):
    source = SimpleNamespace(slug="src")
    calls = _stub_orm(monkeypatch, source, [])
    opt_called = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: opt_called.append(qm) or {})

    result = receivers.copy_table_exports(
        sender=SimpleNamespace(slug="dst"),
        other="SRC",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert result is None
    assert calls["export_filter"] == [{"event": source}]
    assert opt_called == []

def test_V2_107_BB_03_copies_export_with_populated_fields(monkeypatch):
    source = SimpleNamespace(slug="src")
    target = SimpleNamespace(slug="dst")
    exp = _make_export(
        pk=5,
        columns=["q_1"],
        ordering=["-q_1"],
        filters={"track": [1]},
    )
    _stub_orm(monkeypatch, source, [exp])
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {10: 20})
    monkeypatch.setattr(
        receivers, "remap_columns", lambda cols, qm, scm: [f"remapped:{c}" for c in cols]
    )
    monkeypatch.setattr(
        receivers,
        "remap_filters",
        lambda flt, **kw: {"remapped": flt, "opt": kw["option_map"]},
    )

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={1: 2},
        track_map={1: 3},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert exp.pk is None
    assert exp.event is target
    assert exp.columns == ["remapped:q_1"]
    assert exp.ordering == ["remapped:-q_1"]
    assert exp.filters == {"remapped": {"track": [1]}, "opt": {10: 20}}
    assert len(exp.saved) == 1

def test_V2_107_BB_04_copies_export_with_none_fields(monkeypatch):
    source = SimpleNamespace(slug="src")
    target = SimpleNamespace(slug="dst")
    exp = _make_export(pk=9, columns=None, ordering=None, filters=None)
    _stub_orm(monkeypatch, source, [exp])

    col_inputs = []
    flt_inputs = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {})
    monkeypatch.setattr(
        receivers, "remap_columns", lambda cols, qm, scm: col_inputs.append(cols) or cols
    )
    monkeypatch.setattr(
        receivers, "remap_filters", lambda flt, **kw: flt_inputs.append(flt) or flt
    )

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert col_inputs == [[], []]
    assert flt_inputs == [{}]
    assert len(exp.saved) == 1

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_export_bva(pk):
    saved = []
    exp = SimpleNamespace(pk=pk, event=None, columns=[], ordering=[], filters={}, saved=saved)
    exp.save = lambda: saved.append(True)
    return exp

def _setup(monkeypatch, exports_list):
    source = SimpleNamespace(slug="src")
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: source)),
    )
    monkeypatch.setattr(
        TableExport,
        "objects",
        SimpleNamespace(filter=lambda **kw: list(exports_list)),
    )
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {})
    monkeypatch.setattr(receivers, "remap_columns", lambda cols, qm, scm: list(cols))
    monkeypatch.setattr(receivers, "remap_filters", lambda flt, **kw: dict(flt))

def _call(target):
    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )

def test_V2_107_BVA_01_zero_exports(monkeypatch):
    _setup(monkeypatch, [])
    _call(SimpleNamespace(slug="dst"))

def test_V2_107_BVA_02_one_export(monkeypatch):
    target = SimpleNamespace(slug="dst")
    exp1 = _make_export_bva(1)
    _setup(monkeypatch, [exp1])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]

def test_V2_107_BVA_03_two_exports(monkeypatch):
    target = SimpleNamespace(slug="dst")
    exp1, exp2 = _make_export_bva(1), _make_export_bva(2)
    _setup(monkeypatch, [exp1, exp2])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]
    assert exp2.pk is None and exp2.event is target and exp2.saved == [True]
