# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-004` (`merge_speaker_profiles`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/profile.py` (dòng 172–244)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 35`, `E = 48`, `V(G) = 15`, `C2 = 28/28 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-004-WB-01 | `START → 1 → 2 → 3 → 2 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 18 → 19 → 20 → 21 → 22 → 23 → 19 → 25 → 26 → 27 → 28 → 26 → 30 → 31 → 32 → 31 → 33 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 18 → 19 → 20 → 24 → 19 → 25 → 26 → 27 → 29 → 26 → 30 → 31 → 32 → 31 → 33 → EXIT ; START → 1 → 2 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16 → 18 → 19 → 20 → 21 → 23 → 19 → 25 → 26 → 27 → 28 → 26 → 30 → 31 → 32 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) |
| P2 | V2-004-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → 6 → 8 → 9 → 11 → 13 → 15 → 17 → 18 → 19 → 20 → 21 → 23 → 19 → 25 → 26 → 30 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |
| P3 | V2-004-WB-03 | `START → 1 → 2 → 3 → 2 → 5 → 9 → 11 → 13 → 14 → 15 → 17 → 18 → 19 → 25 → 26 → 30 → 31 → 33 → EXIT` | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-004-WB-01 | P1 | `test_merge_speaker_profiles_merges_fields_picture_availability_answers_roles_and_mails` | _patch_atomic(monkeypatch); adopted = []; merged_pic = _FakePicture('merged.png') (+12 thiết lập) | assert result is survivor; assert survivor.name == 'Merged Name'; assert survivor.biography == 'Survivor Bio' (+26 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) | Pass |
| V2-004-WB-02 | P2 | `test_merge_speaker_profiles_handles_survivor_defaults_and_empty_relations` | _patch_atomic(monkeypatch); merged_q1 = _FakeAnswer(1); merged = _make_speaker(code='M2', name='M2', internal_notes='Only merged note', has_arriv… (+2 thiết lập) | assert survivor.internal_notes == 'Only merged note'; assert survivor.has_arrived is False; assert merged.availabilities.deleted is True (+2 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
| V2-004-WB-03 | P3 | `test_merge_speaker_profiles_without_notes_or_merged_picture` | _patch_atomic(monkeypatch); merged_pic = _FakePicture('discarded.png'); merged = _make_speaker(code='M3', name='M3', internal_notes='', has_arrived=True, profile… (+2 thiết lập) | assert survivor.internal_notes == ''; assert merged_pic.saved_fields == [['updated']]; assert 'has_arrived_merged' not in survivor.logged[0][1]['data'] (+1 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py
# U019 (merge_speaker_profiles) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.transaction import Atomic
from pretalx.person.domain import profile as profile_domain
from pretalx.person.enums import SpeakerProfileOrigin


pytestmark = pytest.mark.unit

class _FakeQuerySet:
    def __init__(self, items=None):
        self._items = list(items or [])
        self.deleted = False
        self.updated_kwargs = []

    def all(self):
        return self

    def select_related(self, *args):
        return self

    def delete(self):
        self.deleted = True

    def update(self, **kwargs):
        self.updated_kwargs.append(kwargs)

    def __iter__(self):
        return iter(self._items)

class _FakePicture:
    def __init__(self, name):
        self.name = name
        self.saved_fields = []

    def save(self, update_fields=None):
        self.saved_fields.append(update_fields)

class _FakeAnswer:
    def __init__(self, question_id):
        self.question_id = question_id
        self.speaker = None
        self.saved_fields = []
        self.deleted = False

    def save(self, update_fields=None):
        self.saved_fields.append(update_fields)

    def delete(self):
        self.deleted = True

class _FakeRole:
    def __init__(self, submission_id):
        self.submission_id = submission_id
        self.speaker = None
        self.saved_fields = []
        self.deleted = False

    def save(self, update_fields=None):
        self.saved_fields.append(update_fields)

    def delete(self):
        self.deleted = True

class _FakeMail:
    def __init__(self):
        self.added = []
        self.removed = []
        self.to_speakers = SimpleNamespace(
            add=lambda speaker: self.added.append(speaker),
            remove=lambda speaker: self.removed.append(speaker),
        )

def _patch_atomic(monkeypatch):
    monkeypatch.setattr(Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *args: False)

def _make_speaker(
    *,
    code,
    name,
    biography="",
    email="",
    locale="en",
    internal_notes="",
    has_arrived=False,
    profile_picture=None,
    answers=None,
    mails=None,
):
    speaker = SimpleNamespace(
        code=code,
        name=name,
        biography=biography,
        email=email,
        locale=locale,
        internal_notes=internal_notes,
        has_arrived=has_arrived,
        profile_picture=profile_picture,
        user=SimpleNamespace(pk=1),
        availabilities=_FakeQuerySet(),
        answers=_FakeQuerySet(answers),
        feedback=_FakeQuerySet(),
        mails=_FakeQuerySet(mails),
        saved_calls=[],
        deleted=False,
        logged=[],
    )
    speaker.save = lambda **kwargs: speaker.saved_calls.append(kwargs)
    speaker.delete = lambda: setattr(speaker, "deleted", True)
    speaker.log_action = lambda action, **kwargs: speaker.logged.append(
        (action, kwargs)
    )
    return speaker


def test_merge_speaker_profiles_merges_fields_picture_availability_answers_roles_and_mails(
    monkeypatch,
):
    _patch_atomic(monkeypatch)
    adopted = []
    monkeypatch.setattr(
        profile_domain,
        "adopt_profile_picture",
        lambda speaker, user: adopted.append((speaker, user)),
    )

    merged_pic = _FakePicture("merged.png")
    survivor_pic = _FakePicture("survivor.png")

    survivor_q1 = _FakeAnswer(1)
    survivor_q2 = _FakeAnswer(2)
    merged_q1 = _FakeAnswer(1)
    merged_q2 = _FakeAnswer(2)
    merged_q3 = _FakeAnswer(3)

    role_duplicate = _FakeRole(100)
    role_new = _FakeRole(200)

    class _FakeRoleQuery:
        def __init__(self, items, values=None):
            self._items = items
            self._values = values or []

        def values_list(self, *args, **kwargs):
            return self._values

        def __iter__(self):
            return iter(self._items)

    merged = _make_speaker(
        code="MERGED",
        name="Merged Name",
        biography="Merged Bio",
        email="merged@example.com",
        locale="de",
        internal_notes="Merged note",
        has_arrived=True,
        profile_picture=merged_pic,
        answers=[merged_q1, merged_q2, merged_q3],
        mails=[_FakeMail()],
    )
    survivor = _make_speaker(
        code="SURVIVOR",
        name="Survivor Name",
        biography="Survivor Bio",
        email="survivor@example.com",
        locale="en",
        internal_notes="Survivor note",
        has_arrived=False,
        profile_picture=survivor_pic,
        answers=[survivor_q1, survivor_q2],
    )

    def role_filter(speaker):
        if speaker is survivor:
            return _FakeRoleQuery([], values=[100])
        return _FakeRoleQuery([role_duplicate, role_new])

    monkeypatch.setattr(
        profile_domain, "SpeakerRole", SimpleNamespace(objects=SimpleNamespace(filter=role_filter))
    )

    actor = SimpleNamespace(pk=5)
    result = profile_domain.merge_speaker_profiles(
        merged,
        survivor,
        choices={
            "name": "merged",
            "biography": "survivor",
            "picture": "merged",
            "availability": "merged",
            "question_1": "merged",
            "question_2": "survivor",
        },
        user=actor,
    )

    assert result is survivor
    assert survivor.name == "Merged Name"
    assert survivor.biography == "Survivor Bio"
    assert survivor.internal_notes == "Survivor note\n\nMerged note"
    assert survivor.has_arrived is True
    assert survivor.profile_picture is merged_pic
    assert merged.profile_picture is None
    assert merged.saved_calls == [{"update_fields": ["profile_picture"]}]
    assert adopted == [(survivor, survivor.user)]
    assert survivor_pic.saved_fields == [["updated"]]
    assert survivor.availabilities.deleted is True
    assert merged.availabilities.updated_kwargs == [{"person": survivor}]
    assert survivor_q1.deleted is True
    assert merged_q1.speaker is survivor
    assert merged_q1.saved_fields == [["speaker"]]
    assert merged_q2.deleted is True
    assert merged_q3.speaker is survivor
    assert role_duplicate.deleted is True
    assert role_new.speaker is survivor
    assert role_new.saved_fields == [["speaker"]]
    assert merged.feedback.updated_kwargs == [{"speaker": survivor}]
    assert merged.mails._items[0].added == [survivor]
    assert merged.mails._items[0].removed == [merged]
    assert merged.deleted is True
    assert survivor.saved_calls == [{}]
    assert survivor.logged[0][0] == "pretalx.speaker.merge"
    assert survivor.logged[0][1]["person"] is actor
    assert survivor.logged[0][1]["data"]["internal_notes_merged"] is True
    assert survivor.logged[0][1]["data"]["has_arrived_merged"] is True


def test_merge_speaker_profiles_handles_survivor_defaults_and_empty_relations(
    monkeypatch,
):
    _patch_atomic(monkeypatch)

    class _EmptyRoleQuery:
        def values_list(self, *args, **kwargs):
            return []

        def __iter__(self):
            return iter([])

    monkeypatch.setattr(
        profile_domain,
        "SpeakerRole",
        SimpleNamespace(objects=SimpleNamespace(filter=lambda speaker: _EmptyRoleQuery())),
    )

    merged_q1 = _FakeAnswer(1)
    merged = _make_speaker(
        code="M2",
        name="M2",
        internal_notes="Only merged note",
        has_arrived=False,
        profile_picture=None,
        answers=[merged_q1],
    )
    survivor = _make_speaker(
        code="S2",
        name="S2",
        internal_notes="",
        has_arrived=False,
        profile_picture=None,
    )

    profile_domain.merge_speaker_profiles(merged, survivor, choices={})

    assert survivor.internal_notes == "Only merged note"
    assert survivor.has_arrived is False
    assert merged.availabilities.deleted is True
    assert survivor.availabilities.deleted is False
    assert merged_q1.speaker is survivor


def test_merge_speaker_profiles_without_notes_or_merged_picture(monkeypatch):
    _patch_atomic(monkeypatch)

    class _EmptyRoleQuery:
        def values_list(self, *args, **kwargs):
            return []

        def __iter__(self):
            return iter([])

    monkeypatch.setattr(
        profile_domain,
        "SpeakerRole",
        SimpleNamespace(objects=SimpleNamespace(filter=lambda speaker: _EmptyRoleQuery())),
    )

    merged_pic = _FakePicture("discarded.png")
    merged = _make_speaker(
        code="M3",
        name="M3",
        internal_notes="",
        has_arrived=True,
        profile_picture=merged_pic,
    )
    survivor = _make_speaker(
        code="S3",
        name="S3",
        internal_notes="",
        has_arrived=True,
        profile_picture=None,
    )

    profile_domain.merge_speaker_profiles(
        merged, survivor, choices={"picture": "survivor"}
    )

    assert survivor.internal_notes == ""
    assert merged_pic.saved_fields == [["updated"]]
    assert "has_arrived_merged" not in survivor.logged[0][1]["data"]
    assert "internal_notes_merged" not in survivor.logged[0][1]["data"]
```
