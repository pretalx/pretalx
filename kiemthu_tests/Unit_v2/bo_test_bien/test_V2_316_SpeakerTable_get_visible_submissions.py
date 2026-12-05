"""V2-316 (SpeakerTable.get_visible_submissions) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: self.paginated_rows (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.tables import speaker as speaker_module
from pretalx.orga.tables.speaker import SpeakerTable


def _patch_dependencies(monkeypatch, prefetched_value):
    base_qs = MagicMock()
    base_qs.order_by.return_value = MagicMock()
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=base_qs))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=object()))

    captured = {}

    def fake_prefetch(objects, *lookups):
        captured["objects"] = list(objects)
        for obj in objects:
            obj.visible_submissions = prefetched_value

    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch)
    return captured


def test_v2_316_bb_04_boundary_paginated_rows_len_0(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1"])
    record = SimpleNamespace()
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    with pytest.raises(AttributeError):
        SpeakerTable.get_visible_submissions(table, record)

    assert captured["objects"] == []


def test_v2_316_bb_05_boundary_paginated_rows_len_1(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1"])
    record = SimpleNamespace()
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=record)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == ["s1"]
    assert captured["objects"] == [record]


def test_v2_316_bb_06_boundary_paginated_rows_len_2(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1", "s2"])
    record = SimpleNamespace(id=1)
    other = SimpleNamespace(id=2)
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=record), SimpleNamespace(record=other)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == ["s1", "s2"]
    assert captured["objects"] == [record, other]
    assert other.visible_submissions == ["s1", "s2"]
