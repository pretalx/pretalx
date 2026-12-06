# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-169` (`EventForm.clean_custom_domain`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_169_EventForm_clean_custom_domain.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain') | P1: không đổi sau chuẩn hóa → trả về value, bỏ qua DNS; P2: đổi sang domain mới hợp lệ; P3: xóa domain (đổi sang rỗng/None) | P4: đổi sang domain không hợp lệ (validate_custom_domain ném ValidationError) |
| Trạng thái trỏ DNS (custom_domain_points_to_site) | P1: True (đã trỏ tới SITE_HOST) → không có cảnh báo; P2: False (chưa trỏ tới SITE_HOST) → đặt self.custom_domain_warning | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-169-BB-01` | Phân hoạch | domain: P1 | initial={'custom_domain': 'https://conf.example.com/'} | cleaned_data={'custom_domain': 'https://conf.example.com'} | Trả về 'https://conf.example.com', không gọi validate_custom_domain, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-02` | Phân hoạch | domain: P2; DNS: P1 | initial={}, custom_domain_points_to_site trả về True | cleaned_data={'custom_domain': 'https://new.example.com'} | Trả về 'https://new.example.com', không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-03` | Phân hoạch | domain: P2; DNS: P2 | initial={}, custom_domain_points_to_site trả về False | cleaned_data={'custom_domain': 'https://unpointed.example.com'} | Trả về 'https://unpointed.example.com', self.custom_domain_warning chứa domain và settings.SITE_HOST | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-04` | Phân hoạch | domain: P3 | initial={'custom_domain': 'https://old.example.com'} | cleaned_data={'custom_domain': ''} | Trả về '' (hoặc None theo normalize), không gọi custom_domain_points_to_site, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-05` | Phân hoạch | domain: P4 | initial={}, validate_custom_domain ném ValidationError | cleaned_data={'custom_domain': 'http://localhost'} | Ném ValidationError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_169_EventForm_clean_custom_domain.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_169_EventForm_clean_custom_domain.py
"""V2-169 (EventForm.clean_custom_domain) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain'), trạng thái trỏ DNS (custom_domain_points_to_site)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.conf import settings

from django.core.exceptions import ValidationError

from pretalx.event.interfaces.forms import event as event_form_mod

from pretalx.event.interfaces.forms.event import EventForm

pytestmark = pytest.mark.unit

def _norm(val):
    return (val or "").strip().rstrip("/") or None

def test_V2_169_BB_01(monkeypatch):
    validated = []
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(
        event_form_mod, "validate_custom_domain", lambda v: validated.append(v) or (v, None)
    )
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://conf.example.com"},
        initial={"custom_domain": "https://conf.example.com/"},
    )
    assert EventForm.clean_custom_domain(form) == "https://conf.example.com"
    assert validated == []
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_02(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, {"ip": "1.2.3.4"}))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: True)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://new.example.com"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form) == "https://new.example.com"
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_03(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, {"ip": "9.9.9.9"}))
    monkeypatch.setattr(event_form_mod, "custom_domain_points_to_site", lambda v, r: False)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "https://unpointed.example.com"},
        initial={},
    )
    assert EventForm.clean_custom_domain(form) == "https://unpointed.example.com"
    assert hasattr(form, "custom_domain_warning")
    assert "https://unpointed.example.com" in str(form.custom_domain_warning)
    assert str(settings.SITE_HOST) in str(form.custom_domain_warning)

def test_V2_169_BB_04(monkeypatch):
    dns_called = []
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)
    monkeypatch.setattr(event_form_mod, "validate_custom_domain", lambda v: (v, None))
    monkeypatch.setattr(
        event_form_mod, "custom_domain_points_to_site", lambda v, r: dns_called.append(v) or False
    )
    form = SimpleNamespace(
        cleaned_data={"custom_domain": ""},
        initial={"custom_domain": "https://old.example.com"},
    )
    assert EventForm.clean_custom_domain(form) is None
    assert dns_called == []
    assert not hasattr(form, "custom_domain_warning")

def test_V2_169_BB_05(monkeypatch):
    monkeypatch.setattr(event_form_mod, "normalize_custom_domain", _norm)

    def raise_err(v):
        raise ValidationError("Invalid domain")

    monkeypatch.setattr(event_form_mod, "validate_custom_domain", raise_err)
    form = SimpleNamespace(
        cleaned_data={"custom_domain": "http://localhost"},
        initial={},
    )
    with pytest.raises(ValidationError):
        EventForm.clean_custom_domain(form)
```
