from types import SimpleNamespace
from unittest.mock import MagicMock

import pretalx.api.serializers.access_code as ac_module
from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer
from pretalx.api.serializers.mixins import PretalxSerializer


def _make_rel(first_obj):
    return SimpleNamespace(order_by=lambda *args: SimpleNamespace(first=lambda: first_obj))


def _make_serializer(monkeypatch, request):
    monkeypatch.setattr(PretalxSerializer, "to_representation", lambda self, inst: {})
    s = V1SubmitterAccessCodeSerializer.__new__(V1SubmitterAccessCodeSerializer)
    s.parent = None
    s._context = {"request": request}
    s._track_serializer = SimpleNamespace(
        to_representation=MagicMock(return_value={"expanded": "track"})
    )
    s._submission_type_serializer = SimpleNamespace(
        to_representation=MagicMock(return_value={"expanded": "st"})
    )
    return s


def test_V2_131_C2_both_true(monkeypatch):
    """Phủ nhánh L108->L109 (Đúng) và L113->L114 (Đúng)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: True)
    s = _make_serializer(monkeypatch, request=SimpleNamespace())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=1)),
        submission_types=_make_rel(SimpleNamespace(pk=2)),
    )
    data = s.to_representation(inst)
    assert data == {"track": {"expanded": "track"}, "submission_type": {"expanded": "st"}}


def test_V2_131_C2_both_false_with_objects(monkeypatch):
    """Phủ nhánh L108->L111 (Sai, có track) và L113->L118 (Sai, có submission_type)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: False)
    s = _make_serializer(monkeypatch, request=SimpleNamespace())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=1)),
        submission_types=_make_rel(SimpleNamespace(pk=2)),
    )
    data = s.to_representation(inst)
    assert data == {"track": 1, "submission_type": 2}


def test_V2_131_C2_both_false_with_none(monkeypatch):
    """Phủ nhánh L108->L111 (Sai, track=None) và L113->L118 (Sai, submission_type=None)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: True)
    s = _make_serializer(monkeypatch, request=None)
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data == {"track": None, "submission_type": None}
