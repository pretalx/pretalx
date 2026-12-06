# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-185` (`SpeakerProfileForm.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_185_SpeakerProfileForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-185-BB-01` | Phân hoạch yếu | fields: P1 (không có avatar/availabilities); name: P1 | super().save, apply_speaker_profile_changes, transaction.atomic được stub | fields={}, cleaned_data={"name": "Alice"}, initial={"email": "old@x.com"} | instance.name == "Alice", gọi super().save(commit=True), gọi apply_speaker_profile_changes(instance, changed_data, old_email="old@x.com"), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-02` | Phân hoạch yếu | fields: P2 (chỉ có "avatar") | Stub sẵn | fields={"avatar": avatar_field}, cleaned_data={"name": "Bob", "avatar": "img.png"} | Gọi avatar_field.save(instance, user, "img.png"), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-03` | Phân hoạch yếu | fields: P3 (chỉ có "availabilities") | Stub sẵn | fields={"availabilities": avail_field}, cleaned_data={"name": "Carol", "availabilities": ["slot1"]} | Gọi avail_field.save(instance, ["slot1"]), gọi apply_speaker_profile_changes, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-04` | Phân hoạch yếu | fields: P4 (có cả hai) | Stub sẵn | fields={"avatar": avatar_field, "availabilities": avail_field} | Gọi cả avatar_field.save(...) và avail_field.save(...), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-185-BB-05` | Phân hoạch yếu | cleaned_data["name"]: P2 (thiếu "name") | Stub sẵn | cleaned_data={} | Ném KeyError("name") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_185_SpeakerProfileForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_185_SpeakerProfileForm_save.py
"""V2-185 (SpeakerProfileForm.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django import forms

from django.db import transaction

from pretalx.person.interfaces.forms import profile as profile_forms

from pretalx.person.interfaces.forms.profile import SpeakerProfileForm

def _setup_form(monkeypatch, *, fields, cleaned_data, changed_data=None, initial=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *exc: False)

    super_save = MagicMock()
    monkeypatch.setattr(forms.ModelForm, "save", super_save)

    apply_stub = MagicMock()
    monkeypatch.setattr(profile_forms, "apply_speaker_profile_changes", apply_stub)

    form = SpeakerProfileForm.__new__(SpeakerProfileForm)
    form.instance = SimpleNamespace(name=None)
    form.user = SimpleNamespace(pk=1)
    form.fields = fields
    form.cleaned_data = cleaned_data
    form.changed_data = changed_data if changed_data is not None else ["name"]
    form.initial = initial if initial is not None else {}
    return form, super_save, apply_stub

def test_V2_185_BB_01_without_avatar_and_availabilities(monkeypatch):
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={"name": "Alice"},
        changed_data=["name", "email"],
        initial={"email": "old@x.com"},
    )

    result = form.save(commit=True)

    assert result is form.instance
    assert form.instance.name == "Alice"
    super_save.assert_called_once_with(commit=True)
    apply_stub.assert_called_once_with(form.instance, ["name", "email"], old_email="old@x.com")

def test_V2_185_BB_02_with_avatar_only(monkeypatch):
    avatar_field = SimpleNamespace(save=MagicMock())
    form, _, apply_stub = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field},
        cleaned_data={"name": "Bob", "avatar": "img.png"},
    )

    result = form.save()

    assert result is form.instance
    avatar_field.save.assert_called_once_with(form.instance, form.user, "img.png")
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email=None)

def test_V2_185_BB_03_with_availabilities_only(monkeypatch):
    avail_field = SimpleNamespace(save=MagicMock())
    form, _, apply_stub = _setup_form(
        monkeypatch,
        fields={"availabilities": avail_field},
        cleaned_data={"name": "Carol", "availabilities": ["slot1"]},
    )

    result = form.save()

    assert result is form.instance
    avail_field.save.assert_called_once_with(form.instance, ["slot1"])
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email=None)

def test_V2_185_BB_04_with_both_avatar_and_availabilities(monkeypatch):
    avatar_field = SimpleNamespace(save=MagicMock())
    avail_field = SimpleNamespace(save=MagicMock())
    form, _, _ = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field, "availabilities": avail_field},
        cleaned_data={"name": "Dan", "avatar": "a.jpg", "availabilities": ["s1"]},
    )

    result = form.save()

    assert result is form.instance
    avatar_field.save.assert_called_once_with(form.instance, form.user, "a.jpg")
    avail_field.save.assert_called_once_with(form.instance, ["s1"])

def test_V2_185_BB_05_missing_name_raises_key_error(monkeypatch):
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={},
    )

    with pytest.raises(KeyError):
        form.save()

    super_save.assert_not_called()
    apply_stub.assert_not_called()
```
