# V2-174 (SpeakerTable.__init__) — Bộ test Hộp trắng (C2)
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


def test_c2_branch_perm_none_and_no_update_perm(monkeypatch):
    # Phủ nhánh 1: L267->L268 (has_arrived_permission is None Đúng)
    # và nhánh 3: L271->L272 (not self.has_update_permission Đúng)
    perm_calls = _setup_super(
        monkeypatch, exclude=("c1",), sensitive=("s1", "s2"), has_update=False, perm_return=True
    )
    t = SpeakerTable()
    assert perm_calls == ["mark_arrived"]
    assert t.has_arrived_permission is True
    assert t.exclude == ["c1", "s1", "s2"]


def test_c2_branch_perm_given_and_has_update_perm(monkeypatch):
    # Phủ nhánh 2: L267->L269 (has_arrived_permission is None Sai)
    # và nhánh 4: L271->thoát hàm (not self.has_update_permission Sai)
    perm_calls = _setup_super(
        monkeypatch, exclude=("c1",), sensitive=("s1",), has_update=True, perm_return=False
    )
    t = SpeakerTable(has_arrived_permission=False)
    assert perm_calls == []
    assert t.has_arrived_permission is False
    assert t.exclude == ["c1"]
