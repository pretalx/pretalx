"""V2-091 (User.get_speaker) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self._speakers
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.speaker_cache, self.profiles, create, origin
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.exceptions import ObjectDoesNotExist
from pretalx.person.models import user as user_module
from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_user(*, cache=None, profiles_return=None, profiles_exc=None, speakers=...):
    get_mock = MagicMock()
    if profiles_exc is not None:
        get_mock.side_effect = profiles_exc
    else:
        get_mock.return_value = profiles_return
    select_related_mock = MagicMock(return_value=SimpleNamespace(get=get_mock))
    attrs = {
        "name": "Alice",
        "speaker_cache": {} if cache is None else dict(cache),
        "profiles": SimpleNamespace(select_related=select_related_mock),
    }
    if speakers is not ...:
        attrs["_speakers"] = speakers
    return SimpleNamespace(**attrs), get_mock

def test_V2_091_BB_01_cache_hit():
    cached = SimpleNamespace(pk=1)
    user, get_mock = _make_user(cache={10: cached})
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is cached
    get_mock.assert_not_called()

def test_V2_091_BB_02_prefetched_single_speaker_matching_event():
    prefetched = SimpleNamespace(event_id=10)
    user, get_mock = _make_user(speakers=[prefetched])
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is prefetched
    assert user.speaker_cache[10] is prefetched
    get_mock.assert_not_called()

def test_V2_091_BB_03_prefetched_single_speaker_different_event_falls_back_to_db():
    prefetched = SimpleNamespace(event_id=99)
    db_spk = SimpleNamespace(event_id=10)
    user, get_mock = _make_user(speakers=[prefetched], profiles_return=db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    assert db_spk.user is user
    assert db_spk.event is event
    assert user.speaker_cache[10] is db_spk
    get_mock.assert_called_once_with(event=event)

def test_V2_091_BB_04_no_prefetched_loads_from_db():
    db_spk = SimpleNamespace(event_id=10)
    user, get_mock = _make_user(profiles_return=db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    assert db_spk.user is user
    assert db_spk.event is event
    assert user.speaker_cache[10] is db_spk
    get_mock.assert_called_once_with(event=event)

def test_V2_091_BB_05_missing_in_db_create_false_returns_none(monkeypatch):
    user, _ = _make_user(profiles_exc=ObjectDoesNotExist())
    event = SimpleNamespace(pk=10)
    ctor = MagicMock()
    monkeypatch.setattr(user_module, "SpeakerProfile", ctor)

    result = User.get_speaker(user, event, create=False)

    assert result is None
    assert 10 not in user.speaker_cache
    ctor.assert_not_called()

def test_V2_091_BB_06_missing_in_db_create_true_creates_and_caches(monkeypatch):
    user, _ = _make_user(profiles_exc=ObjectDoesNotExist())
    event = SimpleNamespace(pk=10)
    created = SimpleNamespace(save=MagicMock())
    ctor = MagicMock(return_value=created)
    monkeypatch.setattr(user_module, "SpeakerProfile", ctor)

    result = User.get_speaker(user, event, create=True, origin="manual")

    assert result is created
    ctor.assert_called_once_with(event=event, user=user, name="Alice", origin="manual")
    created.save.assert_called_once()
    assert user.speaker_cache[10] is created

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_user_bva(speakers, db_spk):
    get_mock = MagicMock(return_value=db_spk)
    return (
        SimpleNamespace(
            name="Bob",
            speaker_cache={},
            _speakers=speakers,
            profiles=SimpleNamespace(select_related=MagicMock(return_value=SimpleNamespace(get=get_mock))),
        ),
        get_mock,
    )

def test_V2_091_BB_07_speakers_len_0_skips_prefetch():
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user_bva([], db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    get_mock.assert_called_once_with(event=event)

def test_V2_091_BB_08_speakers_len_1_uses_prefetch():
    prefetched = SimpleNamespace(event_id=10)
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user_bva([prefetched], db_spk)
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is prefetched
    assert user.speaker_cache[10] is prefetched
    get_mock.assert_not_called()

def test_V2_091_BB_09_speakers_len_2_skips_prefetch():
    db_spk = SimpleNamespace(pk=100)
    user, get_mock = _make_user_bva(
        [SimpleNamespace(event_id=10), SimpleNamespace(event_id=11)], db_spk
    )
    event = SimpleNamespace(pk=10)

    result = User.get_speaker(user, event)

    assert result is db_spk
    get_mock.assert_called_once_with(event=event)
