"""V2-358 (create_speaker_profile) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): email, name, tổ hợp email/name, locale
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.person.domain import profile as profile_domain
from pretalx.person.domain.profile import create_speaker_profile
from pretalx.person.enums import SpeakerProfileOrigin


def _patch_speaker_profile(monkeypatch):
    created = []

    class DummyProfile:
        def __init__(self, *, event, name=None, email=None, locale=None, origin=None):
            self.pk = len(created) + 1
            self.event = event
            self.event_id = event.pk
            self.user_id = None
            self.name = name
            self.email = email
            self.locale = locale
            self.origin = origin
            self.saved = False
            self.logs = []
            created.append(self)

        @property
        def effective_email(self):
            return self.email

        def get_display_name(self):
            return self.name or "Unnamed"

        def save(self):
            self.saved = True

        def log_action(self, action, **kwargs):
            self.logs.append(
                SimpleNamespace(
                    action_type=action,
                    is_orga_action=kwargs.get("orga", False),
                    person=kwargs.get("person"),
                    data=kwargs.get("data"),
                )
            )

    monkeypatch.setattr(profile_domain, "SpeakerProfile", DummyProfile)
    return created


def test_V2_358_BB_01(monkeypatch):
    _patch_speaker_profile(monkeypatch)
    event = SimpleNamespace(pk=10)
    orga = SimpleNamespace(pk=99)

    profile = create_speaker_profile(
        event, name="Ann", email="a@x.org", locale="de", log_user=orga
    )

    assert profile.saved is True
    assert (profile.event_id, profile.name, profile.email, profile.locale) == (
        event.pk,
        "Ann",
        "a@x.org",
        "de",
    )
    assert profile.origin == SpeakerProfileOrigin.ORGA
    assert profile.user_id is None
    log = next(entry for entry in profile.logs if entry.action_type == "pretalx.speaker.create")
    assert log.is_orga_action is True
    assert log.person == orga
    assert log.data == {"email": "a@x.org", "name": "Ann"}


@pytest.mark.parametrize(
    "kwargs, expected",
    [
        ({"email": "b@x.org", "name": "", "locale": ""}, (None, "b@x.org", None)),
        ({"name": "Bob", "email": "", "locale": "de"}, ("Bob", None, "de")),
    ],
    ids=["V2-358-BB-02", "V2-358-BB-03"],
)
def test_create_speaker_profile_partial(monkeypatch, kwargs, expected):
    _patch_speaker_profile(monkeypatch)
    event = SimpleNamespace(pk=10)

    profile = create_speaker_profile(event, **kwargs)

    assert profile.saved is True
    assert (profile.name, profile.email, profile.locale) == expected


def test_V2_358_BB_04(monkeypatch):
    created = _patch_speaker_profile(monkeypatch)
    event = SimpleNamespace(pk=10)

    with pytest.raises(
        ValueError, match=r"create_speaker_profile\(\) requires an email or a name"
    ):
        create_speaker_profile(event, name="", email=None)

    assert created == []
