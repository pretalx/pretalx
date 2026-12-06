# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-381` (`replace_question_options`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_381_replace_question_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-381-WB-01 | `START → 1 → 2 → EXIT` | L38→thoát hàm (thoát vòng lặp) |
| P2 | V2-381-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-381-WB-01 | P1 | `test_V2_381_C2_L38_loop_zero_times` | entered = _patch_atomic(monkeypatch); question, delete_mock, create_mock = _make_question() | assert replace_question_options(question=question, options_data=[]) is None; assert entered == ['enter', 'exit']; delete_mock.assert_called_once_with() (+1 assert) | L38→thoát hàm (thoát vòng lặp) | Pass |
| V2-381-WB-02 | P2 | `test_V2_381_C2_L38_loop_multiple_times` | entered = _patch_atomic(monkeypatch); question, delete_mock, create_mock = _make_question() | assert replace_question_options(question=question, options_data=[{'answer': 'Opt1'}, {'answer': 'Opt2', 'posi…; assert entered == ['enter', 'exit']; delete_mock.assert_called_once_with() (+1 assert) | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_381_replace_question_options.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_381_replace_question_options.py
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.submission.domain import question as question_mod
from pretalx.submission.domain.question import replace_question_options


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(question_mod.transaction, "atomic", fake_atomic)
    return entered


def _make_question():
    delete_mock = MagicMock()
    create_mock = MagicMock()
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock


def test_V2_381_C2_L38_loop_zero_times(monkeypatch):
    """Phủ nhánh L38->thoát hàm: vòng lặp 0 lần."""
    entered = _patch_atomic(monkeypatch)
    question, delete_mock, create_mock = _make_question()

    assert replace_question_options(question=question, options_data=[]) is None
    assert entered == ["enter", "exit"]
    delete_mock.assert_called_once_with()
    create_mock.assert_not_called()


def test_V2_381_C2_L38_loop_multiple_times(monkeypatch):
    """Phủ nhánh L38->L39 (lặp) và L38->thoát hàm: vòng lặp 2 lần."""
    entered = _patch_atomic(monkeypatch)
    question, delete_mock, create_mock = _make_question()

    assert (
        replace_question_options(
            question=question,
            options_data=[{"answer": "Opt1"}, {"answer": "Opt2", "position": 1}],
        )
        is None
    )
    assert entered == ["enter", "exit"]
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [
        call(answer="Opt1"),
        call(answer="Opt2", position=1),
    ]
```
