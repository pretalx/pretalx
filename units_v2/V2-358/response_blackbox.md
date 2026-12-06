# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-358` (`create_speaker_profile`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_358_create_speaker_profile.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email | P1: chuỗi email; P2: None/'' | — |
| Name | P1: chuỗi; P2: None/'' | — |
| Tổ hợp email/name | P1: ít nhất một có giá trị | P2: cả hai rỗng → ValueError |
| Locale | P1: 'de'; P2: None/'' → lưu None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-358-BB-01` | Phân hoạch | email: P1; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Ann', email='a@x.org', locale='de', log_user=orga) | Tạo SpeakerProfile(event=E, name='Ann', email='a@x.org', locale='de', origin=ORGA, user=None); log 'pretalx.speaker.create' orga=True data {'email':'a@x.org','name':'Ann'}; trả về profile | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-02` | Phân hoạch | email: P1; name: P2; tổ hợp email/name: P1; locale: P2 | event E | create_speaker_profile(E, email='b@x.org', name='', locale='') | profile.name None, email 'b@x.org', locale None; được tạo thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-03` | Phân hoạch | email: P2; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Bob', email='', locale='de') | profile.email None, name 'Bob', locale 'de' | Đúng như kết quả mong đợi | **Pass** |
| `V2-358-BB-04` | Phân hoạch | tổ hợp email/name: P2 | - | create_speaker_profile(E, name='', email=None) | ValueError 'create_speaker_profile() requires an email or a name'; không tạo bản ghi | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_358_create_speaker_profile.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_358_create_speaker_profile.py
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
```
