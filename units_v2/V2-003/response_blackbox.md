# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-003` (`SpeakerProfileForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`: `is_orga=True`, `essential_only=False`, có `instance`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ của sự kiện | Số lượng phần tử (bước nhảy 1) | 3 ngôn ngữ | 0 ngôn ngữ (cận dưới), 1 ngôn ngữ (biên), 2 ngôn ngữ (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hồ sơ diễn giả truyền vào, Cờ hiển thị email, Chế độ chỉ trường thiết yếu, Quyền ban tổ chức, Ngôn ngữ tài khoản người dùng, Tham số tên truyền vào, Cấu hình thứ tự trường, Tiểu sử ở sự kiện khác của diễn giả, Dữ liệu lịch rảnh gửi lên, Chế độ chỉ đọc.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ của sự kiện | P1: Đúng 1 ngôn ngữ; P2: Từ 2 ngôn ngữ trở lên | I1: 0 ngôn ngữ (danh sách rỗng) |
| Hồ sơ diễn giả truyền vào (instance) | P1: Hồ sơ gắn tài khoản người dùng; P2: Hồ sơ quản lý không gắn tài khoản; P3: Không có hồ sơ (None) | — |
| Cờ hiển thị email (with_email) | P1: Bật (True); P2: Tắt (False) | — |
| Chế độ chỉ trường thiết yếu (essential_only) | P1: Tắt (False); P2: Bật (True) | — |
| Quyền ban tổ chức (is_orga) | P1: Bật (True); P2: Tắt (False) | — |
| Ngôn ngữ tài khoản người dùng | P1: Thuộc danh sách ngôn ngữ sự kiện; P2: Không thuộc danh sách ngôn ngữ sự kiện hoặc không có tài khoản | — |
| Tham số tên truyền vào (name) | P1: Không truyền (lấy từ hồ sơ hoặc tài khoản); P2: Có truyền chuỗi tên | — |
| Cấu hình thứ tự trường (field_configuration) | P1: Có cấu hình (sắp xếp lại thứ tự); P2: Không có cấu hình (đặt nhãn theo CfP) | — |
| Tiểu sử ở sự kiện khác của diễn giả | P1: Có tiểu sử khác (hiển thị gợi ý); P2: Không có tiểu sử khác | — |
| Dữ liệu lịch rảnh gửi lên (availabilities) | P1: Không gửi dữ liệu hoặc dữ liệu hợp lệ | I1: Chuỗi JSON lịch rảnh sai định dạng |
| Chế độ chỉ đọc (read_only) | P1: Tắt (cho phép chỉnh sửa); P2: Bật (khóa trường tên) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-003-BB-01` | Phân hoạch | instance: P1; with_email: P1; essential_only: P1; is_orga: P1; Số ngôn ngữ: P2; Ngôn ngữ tài khoản: P1; name: P1; field_configuration: P2; Tiểu sử khác: P2; availabilities: P1; read_only: P1 | profile có user email 'u@x.org', user.locale='de', profile.name='Pro'; event locales ['en','de']; cfp đặt nhãn tùy biến biography='Về bạn'; không field_configuration | SpeakerProfileForm(instance=profile, event=E, is_orga=True) | fields['name'].initial=='Pro'; email field có placeholder 'u@x.org' (và help_text 'Leave empty to use the account email address (u@x.org).' nếu field chưa có help_text); locale.choices[0]==('', 'Automatic (Deutsch)') rồi named_locales; có 'internal_notes'; fields['biography'].label=='Về bạn'; biography không dùng BiographyWidget | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-02` | Phân hoạch | instance: P1; with_email: P2; essential_only: P1; is_orga: P2; Số ngôn ngữ: P2; name: P1; field_configuration: P1; Tiểu sử khác: P1; availabilities: P1; read_only: P1 | profile có user (user.name='UserName'), profile.name rỗng, biography rỗng; user có profile ở event khác với biography 'Old bio'; field_configuration=[{'key':'biography'},{'key':'name'}] | SpeakerProfileForm(instance=profile, event=E, with_email=False) | Không có 'email', 'locale', 'internal_notes'; name.initial=='UserName'; thứ tự fields bắt đầu bằng biography rồi name; widget biography là BiographyWidget với suggestions chứa {'biography':'Old bio', 'event_name':...} | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-03` | Phân hoạch | instance: P2; with_email: P1; essential_only: P1; is_orga: P1; Số ngôn ngữ: P2; Ngôn ngữ tài khoản: P2; name: P1; availabilities: I1; read_only: P2 | profile managed (user None) name='Mgd'; event locales ['en','de'] locale mặc định 'en'; data có availabilities JSON sai | SpeakerProfileForm(data=..., instance=profile, event=E, is_orga=True, read_only=True) | fields['name'].disabled True, initial 'Mgd'; email field không có placeholder (không có account email); locale.choices[0]==('', 'Automatic (English)'); có 'internal_notes'; availabilities không báo lỗi và form.data giữ nguyên giá trị gửi lên (read_only=True làm mọi field bị disabled nên dữ liệu POST bị bỏ qua) | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-04` | Phân hoạch | instance: P3; with_email: P1; is_orga: P2; name: P2 | - | SpeakerProfileForm(event=E, name='Neu') | 'email' và 'locale' bị bỏ; name.initial=='Neu'; self.user None; không có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-05` | Cận biên | Số ngôn ngữ của sự kiện: 0 ngôn ngữ (cận dưới B - 1) | is_orga=True, essential_only=False, profile có user (điều kiện nền nom); event có 0 ngôn ngữ (locales=[]) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | Trường 'locale' bị bỏ khỏi form | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-06` | Biên | Số ngôn ngữ của sự kiện: 1 ngôn ngữ (biên B) | is_orga=True, essential_only=False, profile có user (điều kiện nền nom); event có 1 ngôn ngữ (locales=['en']) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | Trường 'locale' bị bỏ khỏi form | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-07` | Cận biên | Số ngôn ngữ của sự kiện: 2 ngôn ngữ (cận trên B + 1) | is_orga=True, essential_only=False, profile có user locale='de' (điều kiện nền nom); event có 2 ngôn ngữ (locales=['en','de']) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py
"""V2-003 (SpeakerProfileForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): is_orga & số named_locales
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, event, name, with_email, essential_only, is_orga] → instance, with_email & essential_only, Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales), tên khởi tạo, field_configuration, gợi ý biography, is_orga với internal_notes, bound & lỗi availabilities, read_only
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.interfaces.forms.profile import SpeakerProfileForm
from pretalx.person.interfaces.forms.widgets import BiographyWidget
from pretalx.person.models import SpeakerProfile

_LOCALE_NAMES = {
    "en": "English",
    "de": "Deutsch",
    "fr": "Français",
}


class _DummyQuery:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return list(self._items)

    def filter(self, *args, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def _make_event(*, locales=("en", "de"), locale="en", availabilities=False, profile_fields=()):
    cfp_fields = {}
    if availabilities:
        cfp_fields["availabilities"] = {"visibility": "optional"}
    return SimpleNamespace(
        pk=1,
        locale=locale,
        locales=list(locales),
        named_locales=[(loc, _LOCALE_NAMES.get(loc, loc)) for loc in locales],
        timezone="UTC",
        tz=dt.UTC,
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 12),
        valid_availabilities=_DummyQuery(),
        cfp=SimpleNamespace(
            fields=cfp_fields,
            settings={"count_length_in": "chars"},
            require_availabilities=False,
        ),
        cfp_flow=SimpleNamespace(
            get_step_config=lambda step: {"fields": list(profile_fields)},
        ),
    )


def _make_profile(monkeypatch, *, pk=1, user=None, name="", biography="", other_bios=()):
    monkeypatch.setattr(
        SpeakerProfile,
        "availabilities",
        property(lambda s: _DummyQuery()),
    )
    monkeypatch.setattr(
        SpeakerProfile,
        "validate_unique",
        lambda self, exclude=None: None,
    )
    monkeypatch.setattr(
        profile_forms,
        "other_speaker_profiles",
        lambda inst: _DummyQuery(other_bios),
    )
    profile = SpeakerProfile(pk=pk, name=name, biography=biography)
    profile._state.adding = pk is None
    profile._state.fields_cache["user"] = user
    profile._state.fields_cache["profile_picture"] = None
    return profile


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_003_BB_01(monkeypatch):
    event = _make_event(
        profile_fields=[{"key": "biography", "label": "Về bạn"}],
    )
    user = SimpleNamespace(pk=10, name="ProUser", email="u@x.org", locale="de")
    profile = _make_profile(monkeypatch, pk=1, user=user, name="Pro", biography="Bio")
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert form.fields["name"].initial == "Pro"
    email = form.fields["email"]
    assert email.widget.attrs["placeholder"] == "u@x.org"
    assert email.help_text == "Leave empty to use the account email address (u@x.org)."
    assert form.fields["locale"].choices[0] == ("", "Automatic (Deutsch)")
    assert "internal_notes" in form.fields
    assert str(form.fields["biography"].label) == "Về bạn"
    assert not isinstance(form.fields["biography"].widget, BiographyWidget)


def test_V2_003_BB_02(monkeypatch):
    event = _make_event()
    user = SimpleNamespace(pk=11, name="UserName", email="u@x.org", locale="en")
    profile = _make_profile(
        monkeypatch,
        pk=2,
        user=user,
        name="",
        biography="",
        other_bios=[(9, "PastConf", "Old bio")],
    )
    form = SpeakerProfileForm(
        instance=profile,
        event=event,
        with_email=False,
        field_configuration=[{"key": "biography"}, {"key": "name"}],
    )
    assert not {"email", "locale", "internal_notes"} & set(form.fields)
    assert form.fields["name"].initial == "UserName"
    assert list(form.fields)[:2] == ["biography", "name"]
    widget = form.fields["biography"].widget
    assert isinstance(widget, BiographyWidget)
    assert any(s["biography"] == "Old bio" and "event_name" in s for s in widget.suggestions)


def test_V2_003_BB_03(monkeypatch):
    event = _make_event(availabilities=True)
    profile = _make_profile(monkeypatch, pk=3, user=None, name="Mgd")
    form = SpeakerProfileForm(
        data={"availabilities": "{not json", "name": "x"},
        instance=profile,
        event=event,
        is_orga=True,
        read_only=True,
    )
    assert form.fields["name"].disabled is True
    assert form.fields["name"].initial == "Mgd"
    assert "placeholder" not in form.fields["email"].widget.attrs
    assert form.fields["locale"].choices[0] == ("", "Automatic (English)")
    assert "internal_notes" in form.fields
    # SAI_BANG_B: read_only vô hiệu hoá field nên dữ liệu JSON sai bị bỏ qua, không copy data
    assert "availabilities" not in form.errors
    assert form.data["availabilities"] == "{not json"


def test_V2_003_BB_04(monkeypatch):
    _make_profile(monkeypatch, pk=None)
    form = SpeakerProfileForm(event=_make_event(), name="Neu")
    assert not {"email", "locale"} & set(form.fields)
    assert form.fields["name"].initial == "Neu"
    assert form.user is None
    assert "internal_notes" not in form.fields


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_003_BB_07(monkeypatch):
    event = _make_event()
    user = SimpleNamespace(pk=12, name="User", email="", locale="de")
    profile = _make_profile(monkeypatch, pk=4, user=user)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    choices = list(form.fields["locale"].choices)
    assert choices[0] == ("", "Automatic (Deutsch)")
    assert choices[1:] == list(event.named_locales)
    assert "internal_notes" in form.fields


def test_V2_003_BB_06(monkeypatch):
    event = _make_event(locales=("en",))
    profile = _make_profile(monkeypatch, pk=5, user=SimpleNamespace(pk=13, name="U", email="", locale="en"))
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields


def test_V2_003_BB_05(monkeypatch):
    event = _make_event(locales=())
    profile = _make_profile(monkeypatch, pk=6, user=SimpleNamespace(pk=14, name="U", email="", locale="en"))
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields
```
