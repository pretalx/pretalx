# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-364` (`SpeakerLoginInfoForm.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_364_SpeakerLoginInfoForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.changed_data | P1: chứa "contact_email" → cập nhật speaker.email, lưu và gọi apply_speaker_profile_changes; P2: không chứa "contact_email" → chỉ gọi super().save() | không có |
| Self.cleaned_data.get("contact_email") | P1: chuỗi không rỗng → gán speaker.email bằng chuỗi mới; P2: chuỗi rỗng "" hoặc None → gán speaker.email = None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-364-BB-01` | Phân hoạch | changed_data: P1; contact_email: P1 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": "new@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "new@ex.com"; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-02` | Phân hoạch | changed_data: P1; contact_email: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": ""}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email is None; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-03` | Phân hoạch | changed_data: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["email"], cleaned_data={"email": "u@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "old@ex.com" (không đổi); không gọi speaker.save và apply_speaker_profile_changes | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_364_SpeakerLoginInfoForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_364_SpeakerLoginInfoForm_save.py
"""V2-364 (SpeakerLoginInfoForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.changed_data, self.cleaned_data.get("contact_email")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.db import transaction

from pretalx.person.interfaces.forms import auth as auth_forms

from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm

pytestmark = pytest.mark.unit

def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)
    parent_calls = []
    apply_mock = MagicMock()
    monkeypatch.setattr(LoginInfoForm, "save", lambda self: parent_calls.append(self))
    monkeypatch.setattr(auth_forms, "apply_speaker_profile_changes", apply_mock)
    return parent_calls, apply_mock

def _make_form(changed_data, cleaned_data, old_email="old@ex.com"):
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = list(changed_data)
    form.cleaned_data = dict(cleaned_data)
    form.speaker = SimpleNamespace(email=old_email, save=MagicMock())
    return form

def test_V2_364_BB_01(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": "new@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "new@ex.com"
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )

def test_V2_364_BB_02(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["contact_email"], {"contact_email": ""})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email is None
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )

def test_V2_364_BB_03(monkeypatch):
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = _make_form(["email"], {"email": "u@ex.com"})

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "old@ex.com"
    form.speaker.save.assert_not_called()
    apply_mock.assert_not_called()
```
