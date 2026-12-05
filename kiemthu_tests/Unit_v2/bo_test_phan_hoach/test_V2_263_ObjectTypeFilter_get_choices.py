"""V2-263 (ObjectTypeFilter.get_choices) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-263 (ObjectTypeFilter.get_choices) — Bộ test Phân hoạch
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


def test_V2_263_BB_01(monkeypatch):
    called = False

    def fail_filter(**kwargs):
        nonlocal called
        called = True
        raise AssertionError("Should not query ActivityLog when event is None")

    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(objects=SimpleNamespace(filter=fail_filter)),
    )
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=None))
    assert result == []
    assert called is False


def test_V2_263_BB_02(monkeypatch):
    _stub_orm(monkeypatch, [])
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=SimpleNamespace(pk=1)))
    assert result == []


def test_V2_263_BB_03(monkeypatch):
    _stub_orm(
        monkeypatch,
        [SimpleNamespace(id=2, name="Track"), SimpleNamespace(id=1, name="Event")],
    )
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=SimpleNamespace(pk=1)))
    assert result == [
        FilterChoice(value="1", label="Event"),
        FilterChoice(value="2", label="Track"),
    ]
