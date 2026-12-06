# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-110` (`ConfirmDialogMixin.dispatch`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/mixins.py` (dòng 384–393)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_110_ConfirmDialogMixin_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-110-WB-01 | `START → 1 → 2 → EXIT` | L386→L387 (Đúng) |
| P2 | V2-110-WB-02 | `START → 1 → 3 → 4 → EXIT` | L386→L388 (Sai); L388→L389 (Đúng) |
| P3 | V2-110-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L386→L388 (Sai); L388→L390 (Sai); L390→L392 (Đúng) |
| P4 | V2-110-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L386→L388 (Sai); L388→L390 (Sai); L390→L393 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-110-WB-01 | P1 | `test_c2_use_confirm_dialog_false` | resp = HttpResponse(status=200); view = _make_view(resp, use_dialog=False, apply_result=True) | assert view.dispatch(SimpleNamespace()) is resp; assert 'Pretalx-Dialog' not in resp | L386→L387 (Đúng) | Pass |
| V2-110-WB-02 | P2 | `test_c2_redirect_branch_true` | resp = HttpResponse(status=302, headers={'Location': '/target'}); sentinel = SimpleNamespace(url='/target'); view = _make_view(resp, use_dialog=True, apply_result=False) | assert view.dispatch(SimpleNamespace()) is sentinel | L386→L388 (Sai); L388→L389 (Đúng) | Pass |
| V2-110-WB-03 | P3 | `test_c2_apply_dialog_true` | resp = HttpResponse(status=200); view = _make_view(resp, use_dialog=True, apply_result=True) | assert view.dispatch(SimpleNamespace()) is resp; assert resp['Pretalx-Dialog'] == '1' | L386→L388 (Sai); L388→L390 (Sai); L390→L392 (Đúng) | Pass |
| V2-110-WB-04 | P4 | `test_c2_apply_dialog_false` | resp = HttpResponse(status=200); view = _make_view(resp, use_dialog=True, apply_result=False) | assert view.dispatch(SimpleNamespace()) is resp; assert 'Pretalx-Dialog' not in resp | L386→L388 (Sai); L388→L390 (Sai); L390→L393 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_110_ConfirmDialogMixin_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_110_ConfirmDialogMixin_dispatch.py
# V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _make_view(response, use_dialog, apply_result):
    class _Base:
        def dispatch(self, request, *args, **kwargs):
            return response

    class _View(mixins.ConfirmDialogMixin, _Base):
        def _apply_dialog_templates(self, resp):
            return apply_result

    v = _View()
    v.use_confirm_dialog = use_dialog
    return v


def test_c2_use_confirm_dialog_false():
    # Phủ L386→L387 (Đúng)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=False, apply_result=True)
    assert view.dispatch(SimpleNamespace()) is resp
    assert "Pretalx-Dialog" not in resp


def test_c2_redirect_branch_true(monkeypatch):
    # Phủ L386→L388 (Sai), L388→L389 (Đúng)
    resp = HttpResponse(status=302, headers={"Location": "/target"})
    sentinel = SimpleNamespace(url="/target")
    monkeypatch.setattr(mixins, "htmx_redirect", lambda u: sentinel)
    view = _make_view(resp, use_dialog=True, apply_result=False)
    assert view.dispatch(SimpleNamespace()) is sentinel


def test_c2_apply_dialog_true():
    # Phủ L386→L388 (Sai), L388→L390 (Sai), L390→L392 (Đúng)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=True, apply_result=True)
    assert view.dispatch(SimpleNamespace()) is resp
    assert resp["Pretalx-Dialog"] == "1"


def test_c2_apply_dialog_false():
    # Phủ L386→L388 (Sai), L388→L390 (Sai), L390→L393 (Sai)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=True, apply_result=False)
    assert view.dispatch(SimpleNamespace()) is resp
    assert "Pretalx-Dialog" not in resp
```
