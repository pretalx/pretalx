"""V2-316 (SpeakerTable.get_visible_submissions) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.paginated_rows
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.tables import speaker as speaker_module
from pretalx.orga.tables.speaker import SpeakerTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_v2_316_bb_01_record_already_has_visible_submissions(monkeypatch):
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    sub1 = SimpleNamespace(title="Talk A")
    record = SimpleNamespace(visible_submissions=[sub1])
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == [sub1]
    prefetch_mock.assert_not_called()

def test_v2_316_bb_02_record_without_visible_submissions_triggers_prefetch(monkeypatch):
    sub1 = SimpleNamespace(title="Talk A")
    sub2 = SimpleNamespace(title="Talk B")
    ordered_qs = MagicMock(name="ordered_qs")
    base_qs = MagicMock()
    base_qs.order_by.return_value = ordered_qs
    submissions_for_user_mock = MagicMock(return_value=base_qs)
    prefetch_obj = object()
    prefetch_cls_mock = MagicMock(return_value=prefetch_obj)

    called = {}

    def fake_prefetch_related_objects(objects, *lookups):
        called["objects"] = objects
        called["lookups"] = lookups
        for obj in objects:
            obj.visible_submissions = [sub1, sub2]

    monkeypatch.setattr(speaker_module, "submissions_for_user", submissions_for_user_mock)
    monkeypatch.setattr(speaker_module, "Prefetch", prefetch_cls_mock)
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch_related_objects)

    event = SimpleNamespace(slug="ev")
    user = SimpleNamespace(pk=1)
    record = SimpleNamespace()
    table = SimpleNamespace(
        event=event,
        user=user,
        paginated_rows=[SimpleNamespace(record=record)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == [sub1, sub2]
    submissions_for_user_mock.assert_called_once_with(event, user)
    base_qs.order_by.assert_called_once_with("title")
    prefetch_cls_mock.assert_called_once_with(
        "submissions",
        queryset=ordered_qs,
        to_attr="visible_submissions",
    )
    assert called["objects"] == [record]
    assert called["lookups"] == (prefetch_obj,)

def test_v2_316_bb_03_record_not_in_empty_paginated_rows_raises_attribute_error(monkeypatch):
    base_qs = MagicMock()
    base_qs.order_by.return_value = MagicMock()
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=base_qs))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=object()))
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    record = SimpleNamespace()
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    with pytest.raises(AttributeError):
        SpeakerTable.get_visible_submissions(table, record)

    assert prefetch_mock.call_args[0][0] == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
