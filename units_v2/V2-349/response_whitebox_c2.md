# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-349` (`SpeakerPasswordReset.get_object`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 243–247)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_349_SpeakerPasswordReset_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-349-WB-01 | `START → 1 → 2 → EXIT` | L245→L246 (Đúng) |
| P2 | V2-349-WB-02 | `START → 1 → 3 → EXIT` | L245→L247 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-349-WB-01 | P1 | `test_c2_branch_L245_to_L246_no_user_raises_http404` | view = SpeakerPasswordReset(); view.get_object() | Ném ngoại lệ (pytest.raises(Http404)) | L245→L246 (Đúng) | Pass |
| V2-349-WB-02 | P2 | `test_c2_branch_L245_to_L247_has_user_returns_speaker` | speaker = SimpleNamespace(user=SimpleNamespace(pk=5)); view = SpeakerPasswordReset() | assert view.get_object() is speaker | L245→L247 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_349_SpeakerPasswordReset_get_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_349_SpeakerPasswordReset_get_object.py
# V2-349 (SpeakerPasswordReset.get_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404

from pretalx.orga.views.speaker import SpeakerPasswordReset, SpeakerViewMixin

pytestmark = pytest.mark.unit


def test_c2_branch_L245_to_L246_no_user_raises_http404(monkeypatch):
    """Phủ nhánh L245->L246 (Đúng): not speaker.user -> raise Http404."""
    monkeypatch.setattr(
        SpeakerViewMixin, "get_object", lambda self: SimpleNamespace(user=None)
    )

    view = SpeakerPasswordReset()

    with pytest.raises(Http404):
        view.get_object()


def test_c2_branch_L245_to_L247_has_user_returns_speaker(monkeypatch):
    """Phủ nhánh L245->L247 (Sai): speaker.user truthy -> return speaker."""
    speaker = SimpleNamespace(user=SimpleNamespace(pk=5))
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    assert view.get_object() is speaker
```
