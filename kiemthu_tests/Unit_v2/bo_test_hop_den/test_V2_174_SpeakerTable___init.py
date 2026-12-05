"""V2-174 (SpeakerTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): has_arrived_permission, self.has_update_permission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.orga.tables.speaker import SpeakerTable

pytestmark = pytest.mark.unit

def _setup_super(monkeypatch, *, exclude, sensitive, has_update, perm_return):
    perm_calls = []

    def fake_super_init(self, *args, **kwargs):
        self.exclude = exclude
        self.sensitive_columns = sensitive
        self.has_update_permission = has_update
        self.has_event_permission = lambda name: perm_calls.append(name) or perm_return

    monkeypatch.setattr(SpeakerTable.__mro__[1], "__init__", fake_super_init, raising=False)
    return perm_calls

def test_V2_174_BB_01(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=("a",), sensitive=("email",), has_update=True, perm_return=True
    )
    table = SpeakerTable(has_arrived_permission=None)
    assert table.has_arrived_permission is True
    assert table.exclude == ["a"]
    assert perm_calls == ["mark_arrived"]

def test_V2_174_BB_02(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch,
        exclude=("a",),
        sensitive=("email", "phone"),
        has_update=False,
        perm_return=False,
    )
    table = SpeakerTable(has_arrived_permission=True)
    assert table.has_arrived_permission is True
    assert perm_calls == []
    assert table.exclude == ["a", "email", "phone"]

def test_V2_174_BB_03(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=(), sensitive=("email",), has_update=True, perm_return=True
    )
    table = SpeakerTable(has_arrived_permission=False)
    assert table.has_arrived_permission is False
    assert perm_calls == []
    assert table.exclude == []

def test_V2_174_BB_04(monkeypatch):
    perm_calls = _setup_super(
        monkeypatch, exclude=["x"], sensitive=("email",), has_update=False, perm_return=False
    )
    table = SpeakerTable()
    assert table.has_arrived_permission is False
    assert perm_calls == ["mark_arrived"]
    assert table.exclude == ["x", "email"]
