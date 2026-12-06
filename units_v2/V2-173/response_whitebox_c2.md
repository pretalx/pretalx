# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-173` (`AddSpeakerForm.add_speaker_to`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 270–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-173-WB-01 | `START → 1 → 2 → EXIT` | L271→L272 (Đúng) |
| P2 | V2-173-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L271→L273 (Sai); L275→L276 (Đúng) |
| P3 | V2-173-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L271→L273 (Sai); L275→L280 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-173-WB-01 | P1 | `test_c2_branch_no_speaker_data` | form = SimpleNamespace(has_speaker_data=False) | assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace()) is None | L271→L272 (Đúng) | Pass |
| V2-173-WB-02 | P2 | `test_c2_branch_speaker_has_user_id` | notified = []; spk = SimpleNamespace(user_id=5); sub = SimpleNamespace(pk=1) (+1 thiết lập) | assert AddSpeakerForm.add_speaker_to(form, sub) is spk; assert notified == [((sub, spk), {'locale': 'en'})] | L271→L273 (Sai); L275→L276 (Đúng) | Pass |
| V2-173-WB-03 | P3 | `test_c2_branch_speaker_without_user_id` | invited = []; spk = SimpleNamespace(user_id=None); sub = SimpleNamespace(pk=1) (+1 thiết lập) | assert AddSpeakerForm.add_speaker_to(form, sub, user=None) is spk; assert invited == [((spk,), {'submission': sub, 'user': None})] | L271→L273 (Sai); L275→L280 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_173_AddSpeakerForm_add_speaker_to.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_173_AddSpeakerForm_add_speaker_to.py
# V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.forms import submission as sub_forms
from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit


def test_c2_branch_no_speaker_data():
    # Phủ nhánh 1: L271->L272 (not self.has_speaker_data Đúng)
    form = SimpleNamespace(has_speaker_data=False)
    assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace()) is None


def test_c2_branch_speaker_has_user_id(monkeypatch):
    # Phủ nhánh 2: L271->L273 (Sai) và nhánh 3: L275->L276 (speaker.user_id Đúng)
    notified = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: None)
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=5)
    sub = SimpleNamespace(pk=1)
    form = SimpleNamespace(
        has_speaker_data=True,
        cleaned_data={"locale": "en"},
        _resolve_speaker=lambda user: spk,
        _send_invite_if_requested=lambda *a, **kw: None,
    )
    assert AddSpeakerForm.add_speaker_to(form, sub) is spk
    assert notified == [((sub, spk), {"locale": "en"})]


def test_c2_branch_speaker_without_user_id(monkeypatch):
    # Phủ nhánh 2: L271->L273 (Sai) và nhánh 4: L275->L280 (speaker.user_id Sai)
    invited = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: None)
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: None)
    spk = SimpleNamespace(user_id=None)
    sub = SimpleNamespace(pk=1)
    form = SimpleNamespace(
        has_speaker_data=True,
        cleaned_data={},
        _resolve_speaker=lambda user: spk,
        _send_invite_if_requested=lambda *a, **kw: invited.append((a, kw)),
    )
    assert AddSpeakerForm.add_speaker_to(form, sub, user=None) is spk
    assert invited == [((spk,), {"submission": sub, "user": None})]
```
