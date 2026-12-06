# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-060` (`FormSignalMixin.extra_forms`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 76–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_060_FormSignalMixin_extra_forms.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-060-WB-01 | `START → 1 → 2 → EXIT` | L77→L78 (Đúng) |
| P2 | V2-060-WB-02 | `START → 1 → 3 → 4 → 11 → EXIT` | L77→L79 (Sai); L83→L92 (thoát vòng lặp) |
| P3 | V2-060-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 4 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 7 → 8 → 4 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 7 → 9 → 4 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 7 → 9 → 10 → 4 → 11 → EXIT` | L77→L79 (Sai); L83→L86 (lặp); L83→L92 (thoát vòng lặp); L86→L87 (Đúng); L86→L88 (Sai); L88→L89 (Đúng); L88→L90 (Sai); L90→L83 (Sai); L90→L91 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-060-WB-01 | P1 | `test_c2_no_signal_early_return` | Gọi `test_c2_no_signal_early_return` | assert _make_view('').extra_forms == [] | L77→L78 (Đúng) | Pass |
| V2-060-WB-02 | P2 | `test_c2_signal_zero_responses` | Gọi `test_c2_signal_zero_responses` | assert _make_view('sig').extra_forms == [] | L77→L79 (Sai); L83→L92 (thoát vòng lặp) | Pass |
| V2-060-WB-03 | P3 | `test_c2_all_response_branches` | responses = [(object(), ValueError('err')), (object(), ['f1', 'f2']), (object(), None), (… | assert _make_view('sig').extra_forms == ['f1', 'f2', 'f3'] | L77→L79 (Sai); L83→L86 (lặp); L83→L92 (thoát vòng lặp); L86→L87 (Đúng); L86→L88 (Sai); L88→L89 (Đúng); L88→L90 (Sai); L90→L83 (Sai); L90→L91 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_060_FormSignalMixin_extra_forms.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_060_FormSignalMixin_extra_forms.py
# V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

pytestmark = pytest.mark.unit


def _make_view(signal_path):
    class _DummyView(FormSignalMixin):
        extra_forms_signal = signal_path

        def get_form_kwargs(self):
            return {"k": 1}

    v = _DummyView()
    v.request = SimpleNamespace(event="ev")
    return v


def test_c2_no_signal_early_return():
    # L77->L78 (True)
    assert _make_view("").extra_forms == []


def test_c2_signal_zero_responses(monkeypatch):
    # L77->L79 (False), L83->L92 (0 iter)
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda p: SimpleNamespace(send_robust=lambda **kw: []),
    )
    assert _make_view("sig").extra_forms == []


def test_c2_all_response_branches(monkeypatch):
    # L83->L86 (loop), L86->L87 (Exception), L86->L88 (not Exception),
    # L88->L89 (list), L88->L90 (not list), L90->L83 (falsy), L90->L91 (truthy), L83->L92 (exit)
    responses = [
        (object(), ValueError("err")),
        (object(), ["f1", "f2"]),
        (object(), None),
        (object(), "f3"),
    ]
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda p: SimpleNamespace(send_robust=lambda **kw: list(responses)),
    )
    assert _make_view("sig").extra_forms == ["f1", "f2", "f3"]
```
