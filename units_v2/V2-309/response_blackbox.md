# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-309` (`RemoveSpeakerForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_309_RemoveSpeakerForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Can_delete_profile | P1: truthy (True, 1) -> giữ field delete_profile; P2: falsy (False mặc định, None, 0) -> bỏ field | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-309-BB-01` | Phân hoạch | can_delete_profile: P1 | - | RemoveSpeakerForm(can_delete_profile=True) | 'delete_profile' có trong form.fields, required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-309-BB-02` | Phân hoạch | can_delete_profile: P2 | - | RemoveSpeakerForm(can_delete_profile=None, data={'delete_profile':'on'}) | Field 'delete_profile' bị bỏ; form.is_valid() True và cleaned_data không có 'delete_profile' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_309_RemoveSpeakerForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_309_RemoveSpeakerForm___init.py
"""V2-309 (RemoveSpeakerForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): can_delete_profile
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from i18nfield.strings import LazyI18nString

from pretalx.mail.domain.template import mail_template_by_role

from pretalx.mail.enums import MailTemplateRoles

from pretalx.orga.forms.submission import AddSpeakerForm, RemoveSpeakerForm

from pretalx.person.enums import SpeakerProfileOrigin

from tests.factories import SpeakerFactory, SubmissionFactory

from tests.factories import EventFactory, TeamFactory, UserFactory

from tests.utils import make_orga_user

@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make

MOD = "pretalx.orga.forms.submission"

def set_locales(event, locales, locale="en"):
    event.locales = locales
    event.locale = locale
    event.save()
    event.__dict__.pop("named_locales", None)

def set_template(event, role, subject, text):
    tpl = mail_template_by_role(event, role)
    tpl.subject = LazyI18nString(subject)
    tpl.text = LazyI18nString(text)
    tpl.save()

def _bound_form(event, data):
    form = AddSpeakerForm(event=event, data={})
    form.cleaned_data = data
    return form

def test_V2_309_BB_01():
    form = RemoveSpeakerForm(can_delete_profile=True)
    assert "delete_profile" in form.fields
    assert form.fields["delete_profile"].required is False

def test_V2_309_BB_02():
    form = RemoveSpeakerForm(can_delete_profile=None, data={"delete_profile": "on"})
    assert "delete_profile" not in form.fields
    assert form.is_valid() is True
    assert "delete_profile" not in form.cleaned_data
```
