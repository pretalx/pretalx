# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-367` (`SpeakerAvailabilityForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng event có cfp.request_availabilities=True; P2: đối tượng event có cfp.request_availabilities=False; P3: event=None | — |
| Speaker | P1: đối tượng speaker hợp lệ (truthy); P2: speaker=None | — |
| Event.cfp.require_availabilities | P1: True; P2: False | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-367-BB-01` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=True), speaker=speaker) | self.fields["availabilities"] được tạo với event=event, instance=speaker, required=True, label=_("Availability") | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-02` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=False), speaker=speaker) | self.fields["availabilities"] được tạo với required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-03` | Phân hoạch | event: P2; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=False), speaker=speaker) | Không thêm "availabilities" vào self.fields; không gọi AvailabilitiesField | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-04` | Phân hoạch | event: P3; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=None, speaker=speaker) | Không thêm "availabilities" vào self.fields; self.event is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-05` | Phân hoạch | event: P1; speaker: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True), speaker=None) | Không thêm "availabilities" vào self.fields; self.speaker is None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py
"""V2-367 (SpeakerAvailabilityForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, speaker, event.cfp.require_availabilities
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod

from pretalx.person.interfaces.forms.profile import SpeakerAvailabilityForm

def _stub_deps(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.fields = {}

    field_sentinel = object()
    mock_field = MagicMock(return_value=field_sentinel)
    monkeypatch.setattr(forms.Form, "__init__", fake_init)
    monkeypatch.setattr(profile_mod, "AvailabilitiesField", mock_field)
    return mock_field, field_sentinel

def test_V2_367_BB_01_adds_required_availabilities_field(monkeypatch):
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )
    speaker = SimpleNamespace(pk=1)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.event is event
    assert form.speaker is speaker
    assert form.fields["availabilities"] is sentinel
    mock_field.assert_called_once()
    kwargs = mock_field.call_args.kwargs
    assert kwargs["event"] is event
    assert kwargs["instance"] is speaker
    assert kwargs["required"] is True
    assert str(kwargs["label"]) == "Availability"

def test_V2_367_BB_02_adds_optional_availabilities_field(monkeypatch):
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=False)
    )
    speaker = SimpleNamespace(pk=2)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.fields["availabilities"] is sentinel
    assert mock_field.call_args.kwargs["required"] is False

def test_V2_367_BB_03_request_availabilities_false_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=False, require_availabilities=False)
    )
    speaker = SimpleNamespace(pk=3)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert "availabilities" not in form.fields
    mock_field.assert_not_called()

def test_V2_367_BB_04_event_none_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    speaker = SimpleNamespace(pk=4)

    form = SpeakerAvailabilityForm(event=None, speaker=speaker)

    assert form.event is None
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()

def test_V2_367_BB_05_speaker_none_skips_field(monkeypatch):
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )

    form = SpeakerAvailabilityForm(event=event, speaker=None)

    assert form.speaker is None
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()
```
