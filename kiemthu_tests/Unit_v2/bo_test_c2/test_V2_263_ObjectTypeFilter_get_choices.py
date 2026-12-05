# V2-263 (ObjectTypeFilter.get_choices) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import log as log_module
from pretalx.common.tables.log import ObjectTypeFilter


pytestmark = pytest.mark.unit


def test_V2_263_c2_no_event():
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=None)) == []


def test_V2_263_c2_with_event(monkeypatch):
    class _FakeActivityQS:
        def values_list(self, field, flat=False):
            assert field == "content_type"
            assert flat is True
            return self

        def distinct(self):
            return [2, 1]

    ev = SimpleNamespace(pk=7)
    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(
            objects=SimpleNamespace(
                filter=lambda event: _FakeActivityQS() if event is ev else None
            )
        ),
    )
    monkeypatch.setattr(
        log_module,
        "ContentType",
        SimpleNamespace(
            objects=SimpleNamespace(
                filter=lambda id__in: [
                    SimpleNamespace(id=2, label="Beta"),
                    SimpleNamespace(id=1, label="Alpha"),
                ]
            )
        ),
    )
    monkeypatch.setattr(log_module, "content_type_label", lambda ct: ct.label)
    monkeypatch.setattr(
        log_module,
        "FilterChoice",
        lambda value, label: SimpleNamespace(value=value, label=label),
    )

    choices = ObjectTypeFilter.get_choices(SimpleNamespace(event=ev))
    assert [(c.value, c.label) for c in choices] == [("1", "Alpha"), ("2", "Beta")]
