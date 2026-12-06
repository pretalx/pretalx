# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-367` (`SpeakerAvailabilityForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 187–198)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_367_SpeakerAvailabilityForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-367-WB-01 | `START → 1 → EXIT` | L192→thoát hàm (Sai) |
| P2 | V2-367-WB-02 | `START → 1 → 2 → EXIT` | L192→L193 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-367-WB-01 | P1 | `test_V2_367_C2_branch_L192_false_exits_without_field` | mock_field, _ = _stub_deps(monkeypatch); event = SimpleNamespace(cfp=SimpleNamespace(request_availabilities=False, require_availab…; form = SpeakerAvailabilityForm(event=event, speaker=SimpleNamespace(pk=1)) (+2 thiết l… | assert 'availabilities' not in form.fields; mock_field.assert_not_called(); assert 'availabilities' not in form_no_event.fields (+1 assert) | L192→thoát hàm (Sai) | Pass |
| V2-367-WB-02 | P2 | `test_V2_367_C2_branch_L192_true_adds_availabilities` | mock_field, sentinel = _stub_deps(monkeypatch); event = SimpleNamespace(cfp=SimpleNamespace(request_availabilities=True, require_availabi…; speaker = SimpleNamespace(pk=1) (+1 thiết lập) | assert form.fields['availabilities'] is sentinel; mock_field.assert_called_once() | L192→L193 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_367_SpeakerAvailabilityForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_367_SpeakerAvailabilityForm___init.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from django import forms

from pretalx.person.interfaces.forms import profile as profile_mod
from pretalx.person.interfaces.forms.profile import SpeakerAvailabilityForm


def _stub_deps(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.fields = {}

    sentinel = object()
    mock_field = MagicMock(return_value=sentinel)
    monkeypatch.setattr(forms.Form, "__init__", fake_init)
    monkeypatch.setattr(profile_mod, "AvailabilitiesField", mock_field)
    return mock_field, sentinel


def test_V2_367_C2_branch_L192_true_adds_availabilities(monkeypatch):
    """Phủ nhánh L192→L193 (Đúng): event, speaker và request_availabilities đều truthy."""
    mock_field, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=True, require_availabilities=True)
    )
    speaker = SimpleNamespace(pk=1)

    form = SpeakerAvailabilityForm(event=event, speaker=speaker)

    assert form.fields["availabilities"] is sentinel
    mock_field.assert_called_once()


def test_V2_367_C2_branch_L192_false_exits_without_field(monkeypatch):
    """Phủ nhánh L192→thoát hàm (Sai): điều kiện if sai."""
    mock_field, _ = _stub_deps(monkeypatch)
    event = SimpleNamespace(
        cfp=SimpleNamespace(request_availabilities=False, require_availabilities=False)
    )

    form = SpeakerAvailabilityForm(event=event, speaker=SimpleNamespace(pk=1))
    assert "availabilities" not in form.fields
    mock_field.assert_not_called()

    form_no_event = SpeakerAvailabilityForm(event=None, speaker=SimpleNamespace(pk=1))
    assert "availabilities" not in form_no_event.fields

    form_no_speaker = SpeakerAvailabilityForm(event=event, speaker=None)
    assert "availabilities" not in form_no_speaker.fields
```
