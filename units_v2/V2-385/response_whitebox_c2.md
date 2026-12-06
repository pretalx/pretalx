# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-385` (`SubmissionInfoForm.clean_tags`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 192–196)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_385_SubmissionInfoForm_clean_tags.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-385-WB-01 | `START → 1 → 3 → EXIT` | L194→L196 (Sai) |
| P2 | V2-385-WB-02 | `START → 1 → 2 → 3 → EXIT` | L194→L195 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-385-WB-01 | P1 | `test_V2_385_C2_L194_false_new_instance_skips_private_tags` | filter_mock = MagicMock(); form = SimpleNamespace(cleaned_data={}, instance=SimpleNamespace(_state=SimpleNamespace(a… | assert SubmissionInfoForm.clean_tags(form) == set(); filter_mock.assert_not_called() | L194→L196 (Sai) | Pass |
| V2-385-WB-02 | P2 | `test_V2_385_C2_L194_true_existing_instance_merges_private_tags` | filter_mock = MagicMock(return_value=['priv']); form = SimpleNamespace(cleaned_data={'tags': ['pub']}, instance=SimpleNamespace(_state=Si… | assert SubmissionInfoForm.clean_tags(form) == {'pub', 'priv'}; filter_mock.assert_called_once_with(is_public=False) | L194→L195 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_385_SubmissionInfoForm_clean_tags.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_385_SubmissionInfoForm_clean_tags.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm


def test_V2_385_C2_L194_true_existing_instance_merges_private_tags():
    """Phủ nhánh L194->L195 (Đúng): self.instance._state.adding là False."""
    filter_mock = MagicMock(return_value=["priv"])
    form = SimpleNamespace(
        cleaned_data={"tags": ["pub"]},
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=False),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )

    assert SubmissionInfoForm.clean_tags(form) == {"pub", "priv"}
    filter_mock.assert_called_once_with(is_public=False)


def test_V2_385_C2_L194_false_new_instance_skips_private_tags():
    """Phủ nhánh L194->L196 (Sai): self.instance._state.adding là True."""
    filter_mock = MagicMock()
    form = SimpleNamespace(
        cleaned_data={},
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=True),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )

    assert SubmissionInfoForm.clean_tags(form) == set()
    filter_mock.assert_not_called()
```
