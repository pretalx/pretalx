"""V2-263 (ObjectTypeFilter.get_choices) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.tables import log as log_module
from pretalx.common.tables.filters import FilterChoice
from pretalx.common.tables.log import ObjectTypeFilter

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
