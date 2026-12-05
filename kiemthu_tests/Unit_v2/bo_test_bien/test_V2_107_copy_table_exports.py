"""V2-107 (copy_table_exports) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Danh sách `TableExport` của `source` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-107 (copy_table_exports) — Bộ test Hộp đen: Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event


pytestmark = pytest.mark.unit


def _make_export(pk):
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
    exp1 = _make_export(1)
    _setup(monkeypatch, [exp1])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]


def test_V2_107_BVA_03_two_exports(monkeypatch):
    target = SimpleNamespace(slug="dst")
    exp1, exp2 = _make_export(1), _make_export(2)
    _setup(monkeypatch, [exp1, exp2])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]
    assert exp2.pk is None and exp2.event is target and exp2.saved == [True]
