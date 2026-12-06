# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-393` (`Submission.display_title_with_speakers`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/submission.py` (dòng 587–595)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_393_Submission_display_title_with_speakers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-393-WB-01 | `START → 1 → 3 → EXIT` | L591→L593 (Sai) |
| P2 | V2-393-WB-02 | `START → 1 → 2 → EXIT` | L591→L592 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-393-WB-01 | P1 | `test_V2_393_C2_L591_false_with_speakers` | sub = SimpleNamespace(title='Keynote', sorted_speakers=[object()], display_speaker_names=…; quoted = f'{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}' | assert Submission.display_title_with_speakers.func(sub) == f'{quoted} by Ada Lovelace' | L591→L593 (Sai) | Pass |
| V2-393-WB-02 | P2 | `test_V2_393_C2_L591_true_no_speakers` | sub = SimpleNamespace(title='Keynote', sorted_speakers=[], display_speaker_names=''); expected = f'{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}' | assert Submission.display_title_with_speakers.func(sub) == expected | L591→L592 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_393_Submission_display_title_with_speakers.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_393_Submission_display_title_with_speakers.py
from types import SimpleNamespace

from django.utils import translation

from pretalx.common.text.phrases import phrases
from pretalx.submission.models.submission import Submission


def test_V2_393_C2_L591_true_no_speakers():
    """Phủ nhánh L591->L592 (Đúng): self.sorted_speakers rỗng."""
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Keynote",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected


def test_V2_393_C2_L591_false_with_speakers():
    """Phủ nhánh L591->L593 (Sai): self.sorted_speakers không rỗng."""
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Keynote",
            sorted_speakers=[object()],
            display_speaker_names="Ada Lovelace",
        )
        quoted = f"{phrases.base.quotation_open}Keynote{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == f"{quoted} by Ada Lovelace"
```
