# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-391` (`Submission.get_content_locale_display`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/submission.py` (dòng 487–491)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_391_Submission_get_content_locale_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-391-WB-01 | `START → 1 → 2 → 3 → EXIT` | L489→L490 (Đúng) |
| P2 | V2-391-WB-02 | `START → 1 → 3 → EXIT` | L489→L491 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-391-WB-01 | P1 | `test_V2_391_C2_L489_true_fallback_to_available_locales` | sub = SimpleNamespace(content_locale='fr', event=SimpleNamespace(named_content_locales=[(… | assert Submission.get_content_locale_display(sub) == 'Français' | L489→L490 (Đúng) | Pass |
| V2-391-WB-02 | P2 | `test_V2_391_C2_L489_false_found_in_named_locales` | sub = SimpleNamespace(content_locale='de', event=SimpleNamespace(named_content_locales=[(… | assert Submission.get_content_locale_display(sub) == 'Deutsch' | L489→L491 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_391_Submission_get_content_locale_display.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_391_Submission_get_content_locale_display.py
from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_391_C2_L489_false_found_in_named_locales():
    """Phủ nhánh L489->L491 (Sai): content_locale có trong named_content_locales."""
    sub = SimpleNamespace(
        content_locale="de",
        event=SimpleNamespace(
            named_content_locales=[("de", "Deutsch")],
            available_content_locales=[],
        ),
    )
    assert Submission.get_content_locale_display(sub) == "Deutsch"


def test_V2_391_C2_L489_true_fallback_to_available_locales():
    """Phủ nhánh L489->L490 (Đúng): content_locale không có trong named_content_locales."""
    sub = SimpleNamespace(
        content_locale="fr",
        event=SimpleNamespace(
            named_content_locales=[("de", "Deutsch")],
            available_content_locales=[("fr", "Français")],
        ),
    )
    assert Submission.get_content_locale_display(sub) == "Français"
```
