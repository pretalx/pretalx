# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-325` (`ResetView.get_success_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/auth.py` (dòng 100–105)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_325_ResetView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-325-WB-01 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |
| P2 | V2-325-WB-02 | `START → 1 → 3 → EXIT` | L101→L105 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-325-WB-01 | P1 | `test_v2_325_c2_branch_true_has_event` | view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(slug='pycon'))) | assert ResetView.get_success_url(view) == reverse('orga:event.login', kwargs={'event': 'pycon'}) | L101→L102 (Đúng) | Pass |
| V2-325-WB-02 | P2 | `test_v2_325_c2_branch_false_no_event` | view_none = SimpleNamespace(request=SimpleNamespace(event=None)); view_missing = SimpleNamespace(request=SimpleNamespace()) | assert ResetView.get_success_url(view_none) == reverse('orga:login'); assert ResetView.get_success_url(view_missing) == reverse('orga:login') | L101→L105 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_325_ResetView_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_325_ResetView_get_success_url.py
from types import SimpleNamespace

from django.urls import reverse

from pretalx.orga.views.auth import ResetView


def test_v2_325_c2_branch_true_has_event():
    """Phủ nhánh L101->L102 (True): getattr(self.request, 'event', None) truthy."""
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(slug="pycon")))

    assert ResetView.get_success_url(view) == reverse(
        "orga:event.login", kwargs={"event": "pycon"}
    )


def test_v2_325_c2_branch_false_no_event():
    """Phủ nhánh L101->L105 (False): self.request không có event hoặc event là None."""
    view_none = SimpleNamespace(request=SimpleNamespace(event=None))
    view_missing = SimpleNamespace(request=SimpleNamespace())

    assert ResetView.get_success_url(view_none) == reverse("orga:login")
    assert ResetView.get_success_url(view_missing) == reverse("orga:login")
```
