"""V2-107 (copy_table_exports) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Danh sách `TableExport` của `source`, `other` (slug sự kiện nguồn) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-107 (copy_table_exports) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event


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
