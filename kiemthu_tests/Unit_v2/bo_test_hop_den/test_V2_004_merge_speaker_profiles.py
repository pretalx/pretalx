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
