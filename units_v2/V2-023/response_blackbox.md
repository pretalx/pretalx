# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-023` (`AddSpeakerForm.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_023_AddSpeakerForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Diễn giả (data['speaker']) | P1: hồ sơ diễn giả do hệ thống quản lý có email; P2: hồ sơ diễn giả không do hệ thống quản lý; P3: chuỗi email; P4: rỗng hoặc None | P5: hồ sơ diễn giả do hệ thống quản lý nhưng không có email (khi gửi lời mời) → lỗi send_invite |
| Email (data['email']) | P1: có email (hoặc chép từ speaker); P2: rỗng | — |
| Gửi lời mời (data['send_invite']) | P1: Bật (True); P2: Tắt (False) | — |
| Tên diễn giả (data['name']) | P1: có tên; P2: rỗng hoặc None | — |
| Xác nhận không cần email (data['confirm_email_less']) | P1: Bật (True); P2: Tắt (False) khi đã có email hoặc không có tên | P3: Tắt (False) khi có tên nhưng không có email → lỗi confirm_email_less |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-023-BB-01` | Phân hoạch | speaker: P5; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='') | {'speaker': spk, 'send_invite': True} | Thêm lỗi ở 'send_invite', không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-02` | Phân hoạch | speaker: P1; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='a@b.com') | {'speaker': spk, 'send_invite': True} | Không lỗi, gọi _validate_invite_text(data), trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-03` | Phân hoạch | speaker: P2; send_invite: P2 | SpeakerProfile(is_managed=False, effective_email='') | {'speaker': spk, 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-04` | Phân hoạch | speaker: P3; send_invite: P1 | — | {'speaker': 'new@b.com', 'send_invite': True} | data['email'] == 'new@b.com', gọi _validate_invite_text(data), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-05` | Phân hoạch | speaker: P4; email: P1; send_invite: P2; name: P2 | — | {'speaker': None, 'email': 'e@b.com', 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-06` | Phân hoạch | speaker: P4; email: P2; name: P1; confirm_email_less: P3 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': False} | Thêm lỗi ở 'confirm_email_less', trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-07` | Phân hoạch | speaker: P4; email: P2; name: P1; confirm_email_less: P1 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': True} | Không lỗi, trả về data | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_023_AddSpeakerForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_023_AddSpeakerForm_clean.py
"""V2-023 (AddSpeakerForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data['speaker'], data['email'], data['send_invite'], data['name'], data['confirm_email_less']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django import forms

from pretalx.orga.forms import submission as sub_forms

from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit

class _FakeSpeakerProfile:
    def __init__(self, is_managed=False, effective_email=""):
        self.is_managed = is_managed
        self.effective_email = effective_email

class _StubForm(AddSpeakerForm):
    def __init__(self, cleaned_data):
        self.cleaned_data = dict(cleaned_data)
        self.added_errors = []
        self.validated_invite_calls = []

    def add_error(self, field, error):
        self.added_errors.append((field, str(error)))

    def _validate_invite_text(self, data):
        self.validated_invite_calls.append(data)

@pytest.fixture(autouse=True)
def _patch_deps(monkeypatch):
    monkeypatch.setattr(sub_forms, "SpeakerProfile", _FakeSpeakerProfile)
    monkeypatch.setattr(forms.Form, "clean", lambda self: self.cleaned_data)

def test_V2_023_BB_01_managed_speaker_no_email_send_invite():
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert len(f.added_errors) == 1
    assert f.added_errors[0][0] == "send_invite"
    assert not f.validated_invite_calls

def test_V2_023_BB_02_managed_speaker_with_email_send_invite():
    spk = _FakeSpeakerProfile(is_managed=True, effective_email="a@b.com")
    f = _StubForm({"speaker": spk, "send_invite": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
    assert len(f.validated_invite_calls) == 1

def test_V2_023_BB_03_unmanaged_speaker_no_invite():
    spk = _FakeSpeakerProfile(is_managed=False, effective_email="")
    f = _StubForm({"speaker": spk, "send_invite": False})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
    assert not f.validated_invite_calls

def test_V2_023_BB_04_speaker_email_string_with_invite():
    f = _StubForm({"speaker": "new@b.com", "send_invite": True})
    res = f.clean()
    assert res["email"] == "new@b.com"
    assert not f.added_errors
    assert len(f.validated_invite_calls) == 1

def test_V2_023_BB_05_email_without_invite():
    f = _StubForm({"speaker": None, "email": "e@b.com", "send_invite": False})
    res = f.clean()
    assert res["email"] == "e@b.com"
    assert not f.added_errors
    assert not f.validated_invite_calls

def test_V2_023_BB_06_name_without_email_unconfirmed():
    f = _StubForm({"speaker": None, "email": "", "name": "Alice", "confirm_email_less": False})
    res = f.clean()
    assert res is f.cleaned_data
    assert len(f.added_errors) == 1
    assert f.added_errors[0][0] == "confirm_email_less"

def test_V2_023_BB_07_name_without_email_confirmed():
    f = _StubForm({"speaker": None, "email": "", "name": "Alice", "confirm_email_less": True})
    res = f.clean()
    assert res is f.cleaned_data
    assert not f.added_errors
```
