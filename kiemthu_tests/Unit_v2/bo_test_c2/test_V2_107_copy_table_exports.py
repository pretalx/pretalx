# V2-107 (copy_table_exports) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event


pytestmark = pytest.mark.unit


def _make_export(pk):
    saved = []
    exp = SimpleNamespace(pk=pk, event=None, columns=["c"], ordering=["o"], filters={"f": 1}, saved=saved)
    exp.save = lambda: saved.append(True)
    return exp


def test_c2_source_not_found(monkeypatch):
    # Phủ L125→L126 (Đúng)
    monkeypatch.setattr(
        Event, "objects", SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: None))
    )
    assert (
        receivers.copy_table_exports(
            sender=SimpleNamespace(),
            other="none",
            question_map={},
            track_map={},
            submission_type_map={},
            tag_map={},
            score_category_map={},
        )
        is None
    )


def test_c2_source_found_but_no_exports(monkeypatch):
    # Phủ L125→L127 (Sai), L128→L129 (Đúng)
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: SimpleNamespace(pk=1))),
    )
    monkeypatch.setattr(TableExport, "objects", SimpleNamespace(filter=lambda **kw: []))
    assert (
        receivers.copy_table_exports(
            sender=SimpleNamespace(),
            other="src",
            question_map={},
            track_map={},
            submission_type_map={},
            tag_map={},
            score_category_map={},
        )
        is None
    )


def test_c2_copies_multiple_exports_full_loop(monkeypatch):
    # Phủ L125→L127 (Sai), L128→L130 (Sai), L131→L132 (lặp 2 lần), L131→thoát hàm
    target = SimpleNamespace(pk=2)
    e1, e2 = _make_export(10), _make_export(11)
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: SimpleNamespace(pk=1))),
    )
    monkeypatch.setattr(TableExport, "objects", SimpleNamespace(filter=lambda **kw: [e1, e2]))
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {"o": 1})
    monkeypatch.setattr(receivers, "remap_columns", lambda cols, qm, scm: cols)
    monkeypatch.setattr(receivers, "remap_filters", lambda flt, **kw: flt)

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert e1.pk is None and e1.event is target and e1.saved == [True]
    assert e2.pk is None and e2.event is target and e2.saved == [True]
