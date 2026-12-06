# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-004` (`merge_speaker_profiles`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lựa chọn trường thông tin cơ bản (choices[field]) | P1: Chọn 'merged' (lấy từ hồ sơ bị gộp); P2: Chọn 'survivor' hoặc không truyền (giữ hồ sơ đích) | — |
| Ghi chú nội bộ của hồ sơ bị gộp | P1: Có nội dung; P2: Rỗng | — |
| Ghi chú nội bộ của hồ sơ đích | P1: Có nội dung (nối thêm bằng 2 dấu xuống dòng); P2: Rỗng (gán trực tiếp từ hồ sơ bị gộp) | — |
| Trạng thái đã đến của hồ sơ bị gộp (has_arrived) | P1: Đã đến (True) khi hồ sơ đích chưa đến; P2: Các trường hợp còn lại | — |
| Lựa chọn ảnh đại diện (choices['picture']) | P1: Chọn 'merged'; P2: Chọn 'survivor' hoặc không truyền | — |
| Ảnh đại diện của hồ sơ bị gộp | P1: Có ảnh đại diện; P2: Không có ảnh | — |
| Lựa chọn lịch rảnh (choices['availability']) | P1: Chọn 'merged' (thay bằng lịch rảnh hồ sơ bị gộp); P2: Chọn 'survivor' hoặc không truyền | — |
| Lựa chọn câu trả lời câu hỏi (choices['question_<id>']) | P1: Chọn 'merged'; P2: Không chọn và hồ sơ đích chưa trả lời; P3: Không chọn và hồ sơ đích đã trả lời; P4: Chọn 'survivor' | — |
| Vai trò diễn giả của hồ sơ bị gộp (SpeakerRole) | P1: Trùng bài nộp với hồ sơ đích (xóa vai trò); P2: Thuộc bài nộp riêng (chuyển sang hồ sơ đích) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-004-BB-01` | Phân hoạch | choices[field]: P1; Ghi chú hồ sơ bị gộp: P1; Ghi chú hồ sơ đích: P1; has_arrived: P1; choices['picture']: P1; Ảnh hồ sơ bị gộp: P1; choices['availability']: P1; choices['question_<id>']: P1; SpeakerRole: P1 | merged: name='M', internal_notes='m', has_arrived=True, ảnh pm, 2 availability, answer q1, role ở S1; survivor: name='S', internal_notes='s', has_arrived=False, ảnh ps, 1 availability, answer q1, role ở S1 | choices={'name':'merged','picture':'merged','availability':'merged','question_1':'merged'} | survivor.name=='M'; internal_notes=='s\n\nm'; has_arrived True; survivor.profile_picture==pm, merged.profile_picture None, ps.updated được bump, adopt_profile_picture gọi; availability cũ của survivor bị xóa, 2 availability của merged chuyển sang survivor; answer q1 của survivor bị xóa, answer merged chuyển speaker=survivor; role merged ở S1 bị xóa; merged bị xóa; log 'pretalx.speaker.merge' data có merged_code, choices, internal_notes_merged=True, has_arrived_merged=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-02` | Phân hoạch | choices[field]: P2; Ghi chú hồ sơ bị gộp: P1; Ghi chú hồ sơ đích: P2; has_arrived: P2; choices['picture']: P2; Ảnh hồ sơ bị gộp: P1; choices['availability']: P2; choices['question_<id>']: P2; SpeakerRole: P2 | merged: name='M', internal_notes='m', has_arrived=False, ảnh pm, 2 availability, answer q2, role ở S2 riêng; survivor: name='S', internal_notes='', has_arrived=False, 1 availability, không answer q2 | choices={} | survivor.name=='S'; internal_notes=='m'; has_arrived False, log không có has_arrived_merged; survivor giữ ảnh, pm.updated được bump để dọn file; availability của merged bị xóa, survivor giữ 1; answer q2 chuyển sang survivor; role S2 chuyển speaker=survivor; feedback và mail của merged trỏ về survivor | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-03` | Phân hoạch | choices[field]: P2; Ghi chú hồ sơ bị gộp: P2; Ghi chú hồ sơ đích: P1; choices['availability']: P2; choices['question_<id>']: P3 | merged.internal_notes=''; cả hai trả lời q1 | choices={} | Notes survivor giữ nguyên; log_data không có 'internal_notes_merged'; answer của merged bị xóa, survivor giữ answer q1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-04` | Phân hoạch | choices[field]: P2; choices['availability']: P2; choices['question_<id>']: P4 | chỉ merged trả lời q3 | choices={'question_3':'survivor'} | Answer q3 của merged bị xóa; survivor không có answer q3 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py
"""V2-004 (merge_speaker_profiles) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): choices[field] cho name/biography/email/locale, internal_notes, has_arrived, choices['picture'] & ảnh, choices['availability'], answers (choice question_<id>), SpeakerRole của merged
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from itertools import count
from types import SimpleNamespace
from django.db.transaction import Atomic
from django.utils import timezone
from freezegun import freeze_time
from pretalx.person.domain import profile as profile_domain
from pretalx.person.domain.profile import merge_speaker_profiles

_PK_SEQ = count(1)


class _FakeAvailQS:
    def __init__(self, items=None):
        self._items = list(items or [])

    def all(self):
        return self

    def delete(self):
        self._items.clear()

    def update(self, **kwargs):
        person = kwargs.get("person")
        if person is not None:
            person.availabilities._items.extend(self._items)
        self._items.clear()

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def __iter__(self):
        return iter(self._items)


class _FakeAnswerQS:
    def __init__(self, items=None):
        self._items = list(items or [])

    def select_related(self, *args):
        return self

    def filter(self, **kwargs):
        return _FakeAnswerQS(
            [a for a in self._items if all(getattr(a, k, None) == v for k, v in kwargs.items())]
        )

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def exists(self):
        return bool(self._items)

    def __iter__(self):
        return iter(list(self._items))


class _FakeFeedbackQS:
    def __init__(self, items=None):
        self._items = list(items or [])

    def update(self, **kwargs):
        for item in self._items:
            for k, v in kwargs.items():
                setattr(item, k, v)
                if k == "speaker":
                    item.speaker_id = v.pk


class _FakeMailQS:
    def __init__(self, items=None):
        self._items = list(items or [])

    def all(self):
        return list(self._items)


class _FakeRoleQuery:
    def __init__(self, items):
        self._items = list(items)

    def values_list(self, field, flat=False):
        return [getattr(r, field) for r in self._items]

    def __iter__(self):
        return iter(list(self._items))


class _FakePicture:
    def __init__(self, user=None):
        self.pk = next(_PK_SEQ)
        self.user = user
        self.user_id = user.pk if user else None
        self.updated = timezone.now()

    def save(self, update_fields=None):
        if update_fields and "updated" in update_fields:
            self.updated = timezone.now()
        if update_fields and "user" in update_fields:
            self.user_id = self.user.pk if self.user else None


class _FakeAnswer:
    def __init__(self, question, speaker):
        self.pk = next(_PK_SEQ)
        self.question = question
        self.question_id = question.pk
        self.speaker = speaker
        self.speaker_id = speaker.pk if speaker else None
        self.deleted = False

    def save(self, update_fields=None):
        if self.speaker is not None:
            self.speaker_id = self.speaker.pk
            if self not in self.speaker.answers._items:
                self.speaker.answers._items.append(self)

    def delete(self):
        self.deleted = True
        if self.speaker is not None and self in self.speaker.answers._items:
            self.speaker.answers._items.remove(self)


class _FakeRole:
    def __init__(self, submission, speaker):
        self.pk = next(_PK_SEQ)
        self.submission = submission
        self.submission_id = submission.pk
        self.speaker = speaker
        self.speaker_id = speaker.pk
        self.deleted = False

    def save(self, update_fields=None):
        self.speaker_id = self.speaker.pk if self.speaker else None

    def delete(self):
        self.deleted = True


class _FakeMail:
    def __init__(self, initial_speakers=()):
        self._speakers = list(initial_speakers)
        self.to_speakers = SimpleNamespace(
            add=lambda spk: self._speakers.append(spk) if spk not in self._speakers else None,
            remove=lambda spk: self._speakers.remove(spk) if spk in self._speakers else None,
            all=lambda: list(self._speakers),
        )


class _FakeSpeaker:
    def __init__(self, *, code, name="", internal_notes="", has_arrived=False, user=None):
        self.pk = next(_PK_SEQ)
        self.code = code
        self.name = name
        self.biography = ""
        self.email = ""
        self.locale = "en"
        self.internal_notes = internal_notes
        self.has_arrived = has_arrived
        self.user = user
        self.profile_picture = None
        self.availabilities = _FakeAvailQS()
        self.answers = _FakeAnswerQS()
        self.feedback = _FakeFeedbackQS()
        self.mails = _FakeMailQS()
        self.deleted = False
        self._logs = []

    @property
    def profile_picture_id(self):
        return self.profile_picture.pk if self.profile_picture else None

    def save(self, update_fields=None):
        pass

    def delete(self):
        self.deleted = True

    def log_action(self, action_type, **kwargs):
        self._logs.append(SimpleNamespace(action_type=action_type, **kwargs))

    def logged_actions(self):
        return SimpleNamespace(
            get=lambda action_type: next(
                log for log in self._logs if log.action_type == action_type
            )
        )


def _make_user():
    user = SimpleNamespace(pk=next(_PK_SEQ), profile_picture=None, profile_picture_id=None)
    user.save = lambda update_fields=None: setattr(
        user, "profile_picture_id", user.profile_picture.pk if user.profile_picture else None
    )
    return user


def _patch_env(monkeypatch, roles=()):
    monkeypatch.setattr(Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *args: False)
    role_list = list(roles)

    def role_filter(speaker):
        return _FakeRoleQuery([r for r in role_list if not r.deleted and r.speaker is speaker])

    monkeypatch.setattr(
        profile_domain,
        "SpeakerRole",
        SimpleNamespace(objects=SimpleNamespace(filter=role_filter)),
    )


def _log(obj, action):
    return obj.logged_actions().get(action_type=action)


def test_V2_004_BB_01(monkeypatch, mocker):
    with freeze_time("2026-01-01"):
        s1 = SimpleNamespace(pk=next(_PK_SEQ))
        merged = _FakeSpeaker(code="M1", name="M", internal_notes="m", has_arrived=True, user=None)
        survivor = _FakeSpeaker(
            code="S1", name="S", internal_notes="s", has_arrived=False, user=_make_user()
        )
        pm = _FakePicture(user=None)
        ps = _FakePicture(user=survivor.user)
        merged.profile_picture, survivor.profile_picture = pm, ps
        m_av = [SimpleNamespace(pk=next(_PK_SEQ)) for _ in range(2)]
        s_av = SimpleNamespace(pk=next(_PK_SEQ))
        merged.availabilities._items.extend(m_av)
        survivor.availabilities._items.append(s_av)
        q1 = SimpleNamespace(pk=next(_PK_SEQ))
        s_ans = _FakeAnswer(q1, survivor)
        m_ans = _FakeAnswer(q1, merged)
        survivor.answers._items.append(s_ans)
        merged.answers._items.append(m_ans)
        s_role = _FakeRole(s1, survivor)
        m_role = _FakeRole(s1, merged)
        ps_updated = ps.updated

    _patch_env(monkeypatch, roles=[s_role, m_role])
    spy = mocker.spy(profile_domain, "adopt_profile_picture")
    choices = {
        "name": "merged",
        "picture": "merged",
        "availability": "merged",
        f"question_{q1.pk}": "merged",
    }
    with freeze_time("2026-01-02"):
        merge_speaker_profiles(merged, survivor, choices=choices)

    assert survivor.name == "M"
    assert survivor.internal_notes == "s\n\nm"
    assert survivor.has_arrived is True
    assert survivor.profile_picture_id == pm.pk
    assert merged.profile_picture is None
    assert ps.updated > ps_updated
    spy.assert_called_once()
    assert set(survivor.availabilities.all().values_list("pk", flat=True)) == {a.pk for a in m_av}
    assert s_ans.deleted is True
    assert m_ans.speaker_id == survivor.pk
    assert m_role.deleted is True
    assert merged.deleted is True
    assert s_av.pk not in survivor.availabilities.values_list("pk", flat=True)
    data = _log(survivor, "pretalx.speaker.merge").data
    assert data["merged_code"] == merged.code
    assert data["choices"] == choices
    assert data["internal_notes_merged"] is True
    assert data["has_arrived_merged"] is True


def test_V2_004_BB_02(monkeypatch):
    with freeze_time("2026-01-01"):
        s2 = SimpleNamespace(pk=next(_PK_SEQ))
        merged = _FakeSpeaker(code="M2", name="M", internal_notes="m", has_arrived=False, user=None)
        survivor = _FakeSpeaker(
            code="S2", name="S", internal_notes="", has_arrived=False, user=_make_user()
        )
        pm = _FakePicture(user=None)
        ps = _FakePicture(user=survivor.user)
        merged.profile_picture, survivor.profile_picture = pm, ps
        merged.availabilities._items.extend([SimpleNamespace(pk=next(_PK_SEQ)) for _ in range(2)])
        s_av = SimpleNamespace(pk=next(_PK_SEQ))
        survivor.availabilities._items.append(s_av)
        q2 = SimpleNamespace(pk=next(_PK_SEQ))
        m_ans = _FakeAnswer(q2, merged)
        merged.answers._items.append(m_ans)
        role = _FakeRole(s2, merged)
        feedback = SimpleNamespace(talk=s2, speaker=merged, speaker_id=merged.pk)
        merged.feedback._items.append(feedback)
        mail = _FakeMail([merged])
        merged.mails._items.append(mail)
        pm_updated = pm.updated

    _patch_env(monkeypatch, roles=[role])
    with freeze_time("2026-01-02"):
        merge_speaker_profiles(merged, survivor, choices={})

    assert survivor.name == "S"
    assert survivor.internal_notes == "m"
    assert survivor.has_arrived is False
    assert "has_arrived_merged" not in _log(survivor, "pretalx.speaker.merge").data
    assert survivor.profile_picture_id == ps.pk
    assert pm.updated > pm_updated
    assert list(survivor.availabilities.values_list("pk", flat=True)) == [s_av.pk]
    assert m_ans.speaker_id == survivor.pk
    assert role.speaker_id == survivor.pk
    assert feedback.speaker_id == survivor.pk
    assert list(mail.to_speakers.all()) == [survivor]


def test_V2_004_BB_03(monkeypatch):
    merged = _FakeSpeaker(code="M3", name="M", internal_notes="", user=None)
    survivor = _FakeSpeaker(code="S3", name="S", internal_notes="s", user=_make_user())
    q1 = SimpleNamespace(pk=next(_PK_SEQ))
    s_ans = _FakeAnswer(q1, survivor)
    m_ans = _FakeAnswer(q1, merged)
    survivor.answers._items.append(s_ans)
    merged.answers._items.append(m_ans)

    _patch_env(monkeypatch)
    merge_speaker_profiles(merged, survivor, choices={})

    assert survivor.internal_notes == "s"
    assert "internal_notes_merged" not in _log(survivor, "pretalx.speaker.merge").data
    assert m_ans.deleted is True
    assert list(survivor.answers.values_list("pk", flat=True)) == [s_ans.pk]


def test_V2_004_BB_04(monkeypatch):
    merged = _FakeSpeaker(code="M4", name="M", user=None)
    survivor = _FakeSpeaker(code="S4", name="S", user=_make_user())
    q3 = SimpleNamespace(pk=next(_PK_SEQ))
    m_ans = _FakeAnswer(q3, merged)
    merged.answers._items.append(m_ans)

    _patch_env(monkeypatch)
    merge_speaker_profiles(merged, survivor, choices={f"question_{q3.pk}": "survivor"})

    assert m_ans.deleted is True
    assert not survivor.answers.filter(question=q3).exists()
```
