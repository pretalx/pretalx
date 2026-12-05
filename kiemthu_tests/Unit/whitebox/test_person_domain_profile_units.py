from types import SimpleNamespace

import pytest
from django.db.transaction import Atomic

from pretalx.person.domain import profile as profile_domain
from pretalx.person.enums import SpeakerProfileOrigin

pytestmark = pytest.mark.unit


def test_create_speaker_profile_requires_email_or_name():
    with pytest.raises(ValueError, match="requires an email or a name"):
        profile_domain.create_speaker_profile(SimpleNamespace(pk=1))


def test_create_speaker_profile_saves_and_logs(monkeypatch):
    created = []

    class DummyProfile:
        def __init__(self, **kwargs):
            self.kwargs = kwargs
            self.effective_email = kwargs["email"] or "fallback@example.com"
            self._display_name = kwargs["name"] or "Unnamed"
            self.saved = False
            self.logged = []
            created.append(self)

        def get_display_name(self):
            return self._display_name

        def save(self):
            self.saved = True

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    monkeypatch.setattr(profile_domain, "SpeakerProfile", DummyProfile)
    event = SimpleNamespace(pk=10)
    log_user = SimpleNamespace(pk=99)

    result = profile_domain.create_speaker_profile(
        event,
        name="Ada Lovelace",
        email="ada@example.com",
        locale="en",
        log_user=log_user,
    )

    assert result is created[0]
    assert result.saved is True
    assert result.kwargs == {
        "event": event,
        "name": "Ada Lovelace",
        "email": "ada@example.com",
        "locale": "en",
        "origin": SpeakerProfileOrigin.ORGA,
    }
    assert result.logged == [
        (
            "pretalx.speaker.create",
            {
                "person": log_user,
                "orga": True,
                "data": {"email": "ada@example.com", "name": "Ada Lovelace"},
            },
        )
    ]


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
