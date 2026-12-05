from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import speaker as speaker_module
from pretalx.orga.tables.speaker import SpeakerTable


def test_v2_316_c2_branch_true_prefetches_when_missing_attr(monkeypatch):
    """Phủ nhánh L324->L325 (True): record chưa có visible_submissions."""
    ordered_qs = MagicMock()
    qs = MagicMock()
    qs.order_by.return_value = ordered_qs
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=qs))
    sentinel_prefetch = object()
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=sentinel_prefetch))

    def fake_prefetch(objects, prefetch):
        assert prefetch is sentinel_prefetch
        for obj in objects:
            obj.visible_submissions = ["sub_a"]

    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch)

    rec1 = SimpleNamespace()
    rec2 = SimpleNamespace()
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=rec1), SimpleNamespace(record=rec2)],
    )

    assert SpeakerTable.get_visible_submissions(table, rec1) == ["sub_a"]
    assert rec2.visible_submissions == ["sub_a"]


def test_v2_316_c2_branch_false_returns_cached_attr(monkeypatch):
    """Phủ nhánh L324->L335 (False): record đã có visible_submissions."""
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    rec = SimpleNamespace(visible_submissions=["cached_sub"])
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    assert SpeakerTable.get_visible_submissions(table, rec) == ["cached_sub"]
    prefetch_mock.assert_not_called()
