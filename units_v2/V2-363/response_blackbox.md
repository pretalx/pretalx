# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-363` (`SpeakerLoginInfoForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_363_SpeakerLoginInfoForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung["initial"] | P1: không truyền initial (hoặc không có "contact_email") → tự đặt speaker.email; P2: đã có "contact_email" → giữ nguyên | không có |
| Self.fields["email"].disabled | P1: False → cập nhật email.help_text; P2: True → giữ nguyên email.help_text | không có |
| Contact_email.widget.attrs | P1: chưa có "placeholder" → đặt self.user.email; P2: đã có "placeholder" → giữ nguyên | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-363-BB-01` | Phân hoạch | initial: P1; email.disabled: P1; attrs: P1 | LoginInfoForm.__init__ được stub tạo self.user và self.fields (email.disabled=False, attrs={}) | SpeakerLoginInfoForm(speaker=speaker) với speaker.email="contact@ex.com", user.email="acct@ex.com" | initial["contact_email"] == "contact@ex.com"; email_change_context == {"event": speaker.event, "orga": False}; email.help_text được cập nhật; old_password.required is False; contact_email.widget.attrs["placeholder"] == "acct@ex.com"; contact_email.help_text chứa "acct@ex.com" | Đúng như kết quả mong đợi | **Pass** |
| `V2-363-BB-02` | Phân hoạch | initial: P2; email.disabled: P2; attrs: P2 | LoginInfoForm.__init__ được stub với email.disabled=True, email.help_text="orig", contact_email.widget.attrs={"placeholder": "custom@ex.com"} | SpeakerLoginInfoForm(speaker=speaker, initial={"contact_email": "override@ex.com"}) | initial["contact_email"] == "override@ex.com"; email.help_text == "orig" (không bị ghi đè); placeholder == "custom@ex.com" (không bị ghi đè); old_password.required is False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_363_SpeakerLoginInfoForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_363_SpeakerLoginInfoForm___init.py
"""V2-363 (SpeakerLoginInfoForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs["initial"], self.fields["email"].disabled, contact_email.widget.attrs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm

pytestmark = pytest.mark.unit

def _stub_parent_init(monkeypatch, *, email_disabled=False, contact_attrs=None):
    captured = {}

    def fake_init(self, *args, user=None, **kwargs):
        captured["args"] = args
        captured["user"] = user
        captured["kwargs"] = kwargs
        self.user = user
        self.fields = {
            "email": SimpleNamespace(disabled=email_disabled, help_text="orig"),
            "old_password": SimpleNamespace(required=True, help_text=""),
            "contact_email": SimpleNamespace(
                widget=SimpleNamespace(attrs=dict(contact_attrs or {})),
                help_text="",
            ),
        }

    monkeypatch.setattr(LoginInfoForm, "__init__", fake_init)
    return captured

def test_V2_363_BB_01(monkeypatch):
    captured = _stub_parent_init(monkeypatch, email_disabled=False, contact_attrs={})
    event = SimpleNamespace(slug="ev1")
    user = SimpleNamespace(email="acct@ex.com")
    speaker = SimpleNamespace(email="contact@ex.com", user=user, event=event)

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert form.speaker is speaker
    assert captured["user"] is user
    assert captured["kwargs"]["initial"]["contact_email"] == "contact@ex.com"
    assert form.email_change_context == {"event": event, "orga": False}
    assert "Used to log in and for password resets." in str(form.fields["email"].help_text)
    assert form.fields["old_password"].required is False
    assert "Your old password is only required" in str(form.fields["old_password"].help_text)
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "acct@ex.com"
    assert "acct@ex.com" in str(form.fields["contact_email"].help_text)

def test_V2_363_BB_02(monkeypatch):
    captured = _stub_parent_init(
        monkeypatch,
        email_disabled=True,
        contact_attrs={"placeholder": "custom@ex.com"},
    )
    event = SimpleNamespace(slug="ev1")
    user = SimpleNamespace(email="acct@ex.com")
    speaker = SimpleNamespace(email="contact@ex.com", user=user, event=event)

    form = SpeakerLoginInfoForm(
        speaker=speaker, initial={"contact_email": "override@ex.com"}
    )

    assert captured["kwargs"]["initial"]["contact_email"] == "override@ex.com"
    assert form.fields["email"].help_text == "orig"
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "custom@ex.com"
```
