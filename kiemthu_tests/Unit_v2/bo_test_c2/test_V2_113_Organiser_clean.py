# V2-113 (Organiser.clean) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models.organiser import Organiser


pytestmark = pytest.mark.unit


class _FakeQS:
    def __init__(self, exists_val):
        self._exists = exists_val
        self.excluded = []

    def exclude(self, **kw):
        self.excluded.append(kw)
        return self

    def exists(self):
        return self._exists


def _patch_objects(monkeypatch, exists_val):
    qs = _FakeQS(exists_val)
    monkeypatch.setattr(
        Organiser,
        "objects",
        type("_Mgr", (), {"filter": staticmethod(lambda **kw: qs)})(),
    )
    return qs


def test_c2_empty_slug_returns_early(monkeypatch):
    # Phủ L74→L75 (Đúng)
    _patch_objects(monkeypatch, True)
    org = Organiser(slug="")
    assert org.clean() is None


def test_c2_adding_true_and_exists_false(monkeypatch):
    # Phủ L74→L76 (Sai), L78→L80 (Sai), L80→thoát hàm (Sai)
    qs = _patch_objects(monkeypatch, False)
    org = Organiser(slug="OrgA")
    org._state.adding = True
    assert org.clean() is None
    assert org.slug == "orga"
    assert qs.excluded == []


def test_c2_adding_false_and_exists_true(monkeypatch):
    # Phủ L74→L76 (Sai), L78→L79 (Đúng), L80→L81 (Đúng)
    qs = _patch_objects(monkeypatch, True)
    org = Organiser(pk=5, slug="OrgB")
    org._state.adding = False
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert org.slug == "orgb"
    assert qs.excluded == [{"pk": 5}]
    assert "slug" in exc.value.message_dict
