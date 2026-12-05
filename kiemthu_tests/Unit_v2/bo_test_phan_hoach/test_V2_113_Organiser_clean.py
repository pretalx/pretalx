"""V2-113 (Organiser.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.slug`, `self._state.adding`, Trạng thái trùng `slug` trong CSDL (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-113 (Organiser.clean) — Bộ test Hộp đen: Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models.organiser import Organiser


pytestmark = pytest.mark.unit


class _FakeQS:
    def __init__(self, exists_val):
        self._exists = exists_val
        self.exclude_calls = []

    def exclude(self, **kw):
        self.exclude_calls.append(kw)
        return self

    def exists(self):
        return self._exists


def _stub_manager(monkeypatch, exists_val):
    qs = _FakeQS(exists_val)
    filter_calls = []

    class _Mgr:
        def filter(self, **kw):
            filter_calls.append(kw)
            return qs

    monkeypatch.setattr(Organiser, "objects", _Mgr())
    return filter_calls, qs


def test_V2_113_BB_01_empty_slug_returns_without_query(monkeypatch):
    filter_calls, _ = _stub_manager(monkeypatch, True)
    org = Organiser(slug="")
    assert org.clean() is None
    assert filter_calls == []


def test_V2_113_BB_02_new_organiser_lowercases_slug_and_passes(monkeypatch):
    filter_calls, qs = _stub_manager(monkeypatch, False)
    org = Organiser(slug="MyOrg")
    assert org.clean() is None
    assert org.slug == "myorg"
    assert filter_calls == [{"slug__iexact": "myorg"}]
    assert qs.exclude_calls == []


def test_V2_113_BB_03_new_organiser_duplicate_slug_raises(monkeypatch):
    filter_calls, qs = _stub_manager(monkeypatch, True)
    org = Organiser(slug="MyOrg")
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert org.slug == "myorg"
    assert "slug" in exc.value.message_dict
    assert filter_calls == [{"slug__iexact": "myorg"}]
    assert qs.exclude_calls == []


def test_V2_113_BB_04_existing_organiser_excludes_self_and_passes(monkeypatch):
    _, qs = _stub_manager(monkeypatch, False)
    org = Organiser(pk=10, slug="existing")
    org._state.adding = False
    assert org.clean() is None
    assert qs.exclude_calls == [{"pk": 10}]


def test_V2_113_BB_05_existing_organiser_conflicts_with_other_raises(monkeypatch):
    _, qs = _stub_manager(monkeypatch, True)
    org = Organiser(pk=10, slug="dup")
    org._state.adding = False
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert "slug" in exc.value.message_dict
    assert qs.exclude_calls == [{"pk": 10}]
