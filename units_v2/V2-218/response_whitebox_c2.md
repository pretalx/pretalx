# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-218` (`AnswerOptionViewSet.perform_destroy`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/question.py` (dòng 201–208)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_218_AnswerOptionViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-218-WB-01 | `START → 1 → 2 → EXIT` | L202→L203 (Đúng) |
| P2 | V2-218-WB-02 | `START → 1 → 3 → EXIT` | L202→L206 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-218-WB-01 | P1 | `test_V2_218_C2_branch_L202_true_used_in_answers_raises` | atomic_mock = MagicMock(side_effect=lambda: nullcontext()); super_destroy = MagicMock(); instance = SimpleNamespace(answers=SimpleNamespace(exists=MagicMock(return_value=True)), … (+2 thiết lập) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError, match='You cannot delete an option object that has be…; atomic_mock.assert_not_called(); instance.logged_actions.assert_not_called() (+1 assert) | L202→L203 (Đúng) | Pass |
| V2-218-WB-02 | P2 | `test_V2_218_C2_branch_L202_false_deletes_logs_and_destroys` | events = []; sentinel = object(); logs = SimpleNamespace(delete=lambda: events.append('delete_logs')) (+3 thiết lập) | assert result is sentinel; assert events == ['enter_atomic', 'delete_logs', ('super_destroy', instance), 'exit_atomic'] | L202→L206 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_218_AnswerOptionViewSet_perform_destroy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_218_AnswerOptionViewSet_perform_destroy.py
# V2-218 (AnswerOptionViewSet.perform_destroy) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import question as question_module
from pretalx.api.views.mixins import PretalxViewSetMixin
from pretalx.api.views.question import AnswerOptionViewSet

pytestmark = pytest.mark.unit


def test_V2_218_C2_branch_L202_true_used_in_answers_raises(monkeypatch):
    atomic_mock = MagicMock(side_effect=lambda: nullcontext())
    super_destroy = MagicMock()
    monkeypatch.setattr(question_module.transaction, "atomic", atomic_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    instance = SimpleNamespace(
        answers=SimpleNamespace(exists=MagicMock(return_value=True)),
        logged_actions=MagicMock(),
    )
    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an option object that has been used in answers.",
    ):
        view.perform_destroy(instance)

    atomic_mock.assert_not_called()
    instance.logged_actions.assert_not_called()
    super_destroy.assert_not_called()


def test_V2_218_C2_branch_L202_false_deletes_logs_and_destroys(monkeypatch):
    events = []

    class _RecordingAtomic:
        def __enter__(self):
            events.append("enter_atomic")
            return self

        def __exit__(self, exc_type, exc, tb):
            events.append("exit_atomic")
            return False

    monkeypatch.setattr(
        question_module.transaction, "atomic", lambda: _RecordingAtomic()
    )

    sentinel = object()

    def _fake_super_destroy(self, inst):
        events.append(("super_destroy", inst))
        return sentinel

    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", _fake_super_destroy)

    logs = SimpleNamespace(delete=lambda: events.append("delete_logs"))
    instance = SimpleNamespace(
        answers=SimpleNamespace(exists=MagicMock(return_value=False)),
        logged_actions=MagicMock(return_value=logs),
    )
    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)

    result = view.perform_destroy(instance)

    assert result is sentinel
    assert events == [
        "enter_atomic",
        "delete_logs",
        ("super_destroy", instance),
        "exit_atomic",
    ]
```
