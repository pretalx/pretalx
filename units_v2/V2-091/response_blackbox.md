# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-091` (`User.get_speaker`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_091_User_get_speaker.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách diễn giả tải sẵn (`self._speakers`) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (cận biên `1-1`, không thể < 0), `1` (biên `== 1`), `2` (cận biên `1+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bộ nhớ đệm diễn giả (`self.speaker_cache`), Hồ sơ diễn giả trong CSDL (`self.profiles`), Tự tạo hồ sơ khi thiếu (`create`), Nguồn gốc hồ sơ (`origin`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ nhớ đệm diễn giả (`self.speaker_cache`) | P1: chứa event.pk (trúng cache); P2: không chứa event.pk (trượt cache) | — |
| Danh sách diễn giả tải sẵn (`self._speakers`) | P1: không có thuộc tính _speakers; P2: có 1 phần tử với event_id == event.pk; P3: có 1 phần tử với event_id != event.pk; P4: có độ dài != 1 (0 hoặc ≥2) | — |
| Hồ sơ diễn giả trong CSDL (`self.profiles`) | P1: tồn tại hồ sơ cho event; P2: không tồn tại (ObjectDoesNotExist) | — |
| Tự tạo hồ sơ khi thiếu (`create`) | P1: True (tạo mới khi thiếu); P2: False (trả về None khi thiếu) | — |
| Nguồn gốc hồ sơ (`origin`) | P1: mặc định SpeakerProfileOrigin.CFP; P2: giá trị SpeakerProfileOrigin khác | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-091-BB-01` | Phân hoạch | speaker_cache: P1 | self.speaker_cache={10: cached_spk} | User.get_speaker(self, event(pk=10)) | Trả về cached_spk, không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-02` | Phân hoạch | speaker_cache: P2; _speakers: P2 (len=1, khớp event_id) | self._speakers=[spk(event_id=10)], speaker_cache={} | User.get_speaker(self, event(pk=10)) | Lưu vào speaker_cache[10] và trả về spk, không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-03` | Phân hoạch | speaker_cache: P2; _speakers: P3 (len=1, lệch event_id); profiles: P1 | self._speakers=[spk(event_id=99)], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Truy vấn DB, gán db_spk.user=self, db_spk.event=event, lưu speaker_cache[10], trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-04` | Phân hoạch | speaker_cache: P2; _speakers: P1 (không có); profiles: P1 | Không có _speakers, profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Gán user, event, cập nhật speaker_cache[10], trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-05` | Phân hoạch | speaker_cache: P2; _speakers: P1; profiles: P2; create: P2 (False) | profiles.get ném ObjectDoesNotExist | User.get_speaker(self, event(pk=10), create=False) | Trả về None, không ghi speaker_cache[10], không tạo SpeakerProfile | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-06` | Phân hoạch | speaker_cache: P2; _speakers: P1; profiles: P2; create: P1 (True); origin: P2 | profiles.get ném ObjectDoesNotExist, self.name="Alice" | User.get_speaker(self, event(pk=10), create=True, origin="manual") | Tạo SpeakerProfile(event=event, user=self, name="Alice", origin="manual"), gọi save(), lưu speaker_cache[10], trả về hồ sơ mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-07` | Cận biên | len(self._speakers) == 0 (1 - 1, P4) | self._speakers=[], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Bỏ qua _speakers, truy vấn self.profiles và trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-08` | Biên | len(self._speakers) == 1 (biên đúng == 1, P2) | self._speakers=[prefetched(event_id=10)] | User.get_speaker(self, event(pk=10)) | Dùng trực tiếp prefetched, lưu vào speaker_cache[10], không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-09` | Cận biên | len(self._speakers) == 2 (1 + 1, P4) | self._speakers=[spk1(event_id=10), spk2(event_id=11)], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Bỏ qua _speakers do len != 1, truy vấn self.profiles và trả về db_spk | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_091_User_get_speaker.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_091_User_get_speaker.py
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
```
