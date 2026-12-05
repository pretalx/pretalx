"""V2-241 (AvailabilitiesField.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, instance, kwargs['initial'], kwargs['help_text']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit

def test_V2_241_BB_01_auto_serializes_initial_and_sets_default_help_text(monkeypatch):
    calls = []

    def fake_serialize(self, ev, inst):
        calls.append((ev, inst))
        return '{"availabilities": []}'

    monkeypatch.setattr(AvailabilitiesField, "_serialize", fake_serialize)
    ev = SimpleNamespace(slug="ev")
    inst = SimpleNamespace(pk=1)

    field = AvailabilitiesField(event=ev, instance=inst, resolution="15m")

    assert calls == [(ev, inst)]
    assert field.event is ev
    assert field.instance is inst
    assert field.resolution == "15m"
    assert field.initial == '{"availabilities": []}'
    assert field.help_text == AvailabilitiesField.default_help_text
    assert field.added_help_text == AvailabilitiesField.default_help_text

def test_V2_241_BB_02_preserves_explicit_initial_and_help_text(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    ev = SimpleNamespace(slug="ev")
    inst = SimpleNamespace(pk=1)

    field = AvailabilitiesField(
        event=ev, instance=inst, initial="custom", help_text="My help"
    )

    assert field.initial == "custom"
    assert field.help_text == "My help"
    assert field.added_help_text == AvailabilitiesField.default_help_text

def test_V2_241_BB_03_missing_event_skips_serialize(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    field = AvailabilitiesField(event=None, instance=SimpleNamespace(pk=1))
    assert field.initial is None

def test_V2_241_BB_04_missing_instance_skips_serialize(monkeypatch):
    monkeypatch.setattr(
        AvailabilitiesField,
        "_serialize",
        lambda self, ev, inst: (_ for _ in ()).throw(AssertionError("should not serialize")),
    )
    field = AvailabilitiesField(event=SimpleNamespace(slug="ev"), instance=None)
    assert field.initial is None
