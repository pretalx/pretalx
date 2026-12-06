# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-352` (`SubmissionSpeakers.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 475–478)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_352_SubmissionSpeakers_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-352-WB-01 | `START → 1 → 3 → EXIT` | L476→L478 (Sai) |
| P2 | V2-352-WB-02 | `START → 1 → 2 → EXIT` | L476→L477 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-352-WB-01 | P1 | `test_c2_branch_L476_to_L478_has_perm_calls_super` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); view = SubmissionSpeakers() (+3 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(req, 1, key='val') | L476→L478 (Sai) | Pass |
| V2-352-WB-02 | P2 | `test_c2_branch_L476_to_L477_no_perm_raises_http404` | super_mock = MagicMock(); view = SubmissionSpeakers(); view.object = SimpleNamespace(pk=1) (+2 thiết lập) | Ném ngoại lệ (pytest.raises(Http404)); super_mock.assert_not_called() | L476→L477 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_352_SubmissionSpeakers_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_352_SubmissionSpeakers_post.py
# V2-352 (SubmissionSpeakers.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404
from django.views.generic import FormView

from pretalx.orga.views.submission import SubmissionSpeakers

pytestmark = pytest.mark.unit


def test_c2_branch_L476_to_L477_no_perm_raises_http404(monkeypatch):
    """Phủ nhánh L476->L477 (Đúng): not has_perm -> raise Http404."""
    super_mock = MagicMock()
    monkeypatch.setattr(FormView, "post", super_mock)

    view = SubmissionSpeakers()
    view.object = SimpleNamespace(pk=1)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=False)))

    with pytest.raises(Http404):
        view.post(req)

    super_mock.assert_not_called()


def test_c2_branch_L476_to_L478_has_perm_calls_super(monkeypatch):
    """Phủ nhánh L476->L478 (Sai): has_perm True -> super().post(request, *args, **kwargs)."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(FormView, "post", super_mock)

    view = SubmissionSpeakers()
    view.object = SimpleNamespace(pk=1)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=MagicMock(return_value=True)))

    result = view.post(req, 1, key="val")

    assert result is sentinel
    super_mock.assert_called_once_with(req, 1, key="val")
```
