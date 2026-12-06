# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-299` (`TrustedPlainMailTextPlaceholder.render_sample`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 168–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-299-WB-01 | `START → 1 → 2 → EXIT` | L169→L170 (Đúng) |
| P2 | V2-299-WB-02 | `START → 1 → 3 → EXIT` | L169→L171 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-299-WB-01 | P1 | `test_V2_299_C2_branch_L169_true_callable` | obj = SimpleNamespace(_sample=lambda ev: f'slug={ev.slug}') | assert TrustedPlainMailTextPlaceholder.render_sample(obj, SimpleNamespace(slug='demo')) == 'slug=demo' | L169→L170 (Đúng) | Pass |
| V2-299-WB-02 | P2 | `test_V2_299_C2_branch_L169_false_not_callable` | obj = SimpleNamespace(_sample='Plain text') | assert TrustedPlainMailTextPlaceholder.render_sample(obj, None) == 'Plain text' | L169→L171 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py
"""V2-299 · TrustedPlainMailTextPlaceholder.render_sample — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace

from pretalx.mail.domain.placeholders import TrustedPlainMailTextPlaceholder


def test_V2_299_C2_branch_L169_true_callable():
    """Nhánh C2 #1: L169→L170 (Đúng: callable(self._sample) -> gọi self._sample(event))."""
    obj = SimpleNamespace(_sample=lambda ev: f"slug={ev.slug}")
    assert (
        TrustedPlainMailTextPlaceholder.render_sample(obj, SimpleNamespace(slug="demo"))
        == "slug=demo"
    )


def test_V2_299_C2_branch_L169_false_not_callable():
    """Nhánh C2 #2: L169→L171 (Sai: not callable(self._sample) -> trả về self._sample)."""
    obj = SimpleNamespace(_sample="Plain text")
    assert TrustedPlainMailTextPlaceholder.render_sample(obj, None) == "Plain text"
```
