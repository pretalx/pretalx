# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-116` (`collect_signal`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/context_processors.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_116_collect_signal.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-116-WB-01 | `START → 1 → 2 → 7 → EXIT` | L15→L20 (thoát vòng lặp) |
| P2 | V2-116-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 7 → EXIT` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng) |
| P3 | V2-116-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → 2 → 7 → EXIT` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L18 (Sai); L18→L19 (Đúng) |
| P4 | V2-116-WB-04 | `START → 1 → 2 → 3 → 5 → 2 → 7 → EXIT` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L18 (Sai); L18→L15 (Sai) |
| P5 | V2-116-WB-05 | `START → 1 → 2 → 3 → 4 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 7 → EXIT` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng); L16→L18 (Sai); L18→L15 (Sai); L18→L19 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-116-WB-01 | P1 | `test_c2_loop_zero_iterations` | sig = SimpleNamespace(send_robust=lambda **kwargs: []) | assert collect_signal(sig, {}) == [] | L15→L20 (thoát vòng lặp) | Pass |
| V2-116-WB-02 | P2 | `test_c2_list_branch_and_inner_filter` | sig = SimpleNamespace(send_robust=lambda **kwargs: [('r1', ['ok', ValueError('skip'), 'ok… | assert collect_signal(sig, {'event': 'e'}) == ['ok', 'ok2'] | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng) | Pass |
| V2-116-WB-03 | P3 | `test_c2_non_list_non_exception_branch` | sig = SimpleNamespace(send_robust=lambda **kwargs: [('r1', {'url': '/a'})]) | assert collect_signal(sig, {}) == [{'url': '/a'}] | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L18 (Sai); L18→L19 (Đúng) | Pass |
| V2-116-WB-04 | P4 | `test_c2_non_list_exception_branch` | sig = SimpleNamespace(send_robust=lambda **kwargs: [('r1', RuntimeError('fail'))]) | assert collect_signal(sig, {}) == [] | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L18 (Sai); L18→L15 (Sai) | Pass |
| V2-116-WB-05 | P5 | `test_c2_loop_multiple_iterations_all_paths` | sig = SimpleNamespace(send_robust=lambda **kwargs: [('r1', [1, KeyError('e')]), ('r2', 2)… | assert collect_signal(sig, {}) == [1, 2] | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng); L16→L18 (Sai); L18→L15 (Sai); L18→L19 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_116_collect_signal.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_116_collect_signal.py
# V2-116 (collect_signal) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.orga.context_processors import collect_signal

pytestmark = pytest.mark.unit


def test_c2_loop_zero_iterations():
    """Phủ nhánh L15→L20 (thoát vòng lặp ngay, 0 lần lặp)."""
    sig = SimpleNamespace(send_robust=lambda **kwargs: [])
    assert collect_signal(sig, {}) == []


def test_c2_list_branch_and_inner_filter():
    """Phủ nhánh L15→L16 (lặp) và L16→L17 (Đúng) với cả phần tử thường và Exception trong list."""
    sig = SimpleNamespace(
        send_robust=lambda **kwargs: [("r1", ["ok", ValueError("skip"), "ok2"])]
    )
    assert collect_signal(sig, {"event": "e"}) == ["ok", "ok2"]


def test_c2_non_list_non_exception_branch():
    """Phủ nhánh L16→L18 (Sai) và L18→L19 (Đúng)."""
    sig = SimpleNamespace(send_robust=lambda **kwargs: [("r1", {"url": "/a"})])
    assert collect_signal(sig, {}) == [{"url": "/a"}]


def test_c2_non_list_exception_branch():
    """Phủ nhánh L16→L18 (Sai) và L18→L15 (Sai — bỏ qua Exception)."""
    sig = SimpleNamespace(send_robust=lambda **kwargs: [("r1", RuntimeError("fail"))])
    assert collect_signal(sig, {}) == []


def test_c2_loop_multiple_iterations_all_paths():
    """Phủ vòng lặp >= 2 lần đi qua cả L16→L17, L18→L19 và L18→L15."""
    sig = SimpleNamespace(
        send_robust=lambda **kwargs: [
            ("r1", [1, KeyError("e")]),
            ("r2", 2),
            ("r3", Exception("x")),
        ]
    )
    assert collect_signal(sig, {}) == [1, 2]
```
