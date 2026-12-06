# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-358` (`create_speaker_profile`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/domain/profile.py` (dòng 21–41)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_358_create_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-358-WB-01 | `START → 1 → 2 → EXIT` | L25→L26 (Đúng) |
| P2 | V2-358-WB-02 | `START → 1 → 3 → EXIT` | L25→L27 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-358-WB-01 | P1 | `test_create_speaker_profile_requires_email_or_name` | profile_domain.create_speaker_profile(SimpleNamespace(pk=1)) | Ném ngoại lệ (pytest.raises(ValueError, match='requires an email or a name')) | L25→L26 (Đúng) | Pass |
| V2-358-WB-02 | P2 | `test_create_speaker_profile_saves_and_logs` | created = []; event = SimpleNamespace(pk=10); log_user = SimpleNamespace(pk=99) (+1 thiết lập) | assert result is created[0]; assert result.saved is True; assert result.kwargs == {'event': event, 'name': 'Ada Lovelace', 'email': 'ada@example.com', 'locale': 'en', … (+1 assert) | L25→L27 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_358_create_speaker_profile.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_358_create_speaker_profile.py
# U191 (create_speaker_profile) — Bộ test Hộp trắng (C2)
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
```
