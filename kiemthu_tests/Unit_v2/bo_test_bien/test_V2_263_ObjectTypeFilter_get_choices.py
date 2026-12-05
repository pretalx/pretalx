# V2-263 (ObjectTypeFilter.get_choices) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.tables import log as log_module
from pretalx.common.tables.filters import FilterChoice
from pretalx.common.tables.log import ObjectTypeFilter


pytestmark = pytest.mark.unit


def _stub_orm(monkeypatch, content_types):
    ct_ids = [ct.id for ct in content_types]

    class _FakeActivityQS:
        def values_list(self, field, flat=False):
            return self

        def distinct(self):
            return ct_ids

    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(
            objects=SimpleNamespace(filter=lambda **kwargs: _FakeActivityQS())
        ),
    )
    monkeypatch.setattr(
        log_module,
        "ContentType",
        SimpleNamespace(
            objects=SimpleNamespace(filter=lambda id__in: list(content_types))
        ),
    )
    monkeypatch.setattr(log_module, "content_type_label", lambda ct: ct.name)


def test_V2_263_BB_04(monkeypatch):
    _stub_orm(monkeypatch, [])
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == []


def test_V2_263_BB_05(monkeypatch):
    _stub_orm(monkeypatch, [SimpleNamespace(id=10, name="Room")])
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == [
        FilterChoice(value="10", label="Room")
    ]


def test_V2_263_BB_06(monkeypatch):
    _stub_orm(
        monkeypatch,
        [SimpleNamespace(id=5, name="Zeta"), SimpleNamespace(id=3, name="Alpha")],
    )
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == [
        FilterChoice(value="3", label="Alpha"),
        FilterChoice(value="5", label="Zeta"),
    ]
