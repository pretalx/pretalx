# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-218` (`AnswerOptionViewSet.perform_destroy`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_218_AnswerOptionViewSet_perform_destroy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: tùy chọn chưa dùng trong câu trả lời (instance.answers.exists() == False) | P2: tùy chọn đã dùng trong câu trả lời (instance.answers.exists() == True) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-218-BB-01` | Phân hoạch | instance: P1 | instance.answers.exists() trả về False; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Mở transaction.atomic(), gọi option_obj.logged_actions().delete() rồi trả về kết quả super().perform_destroy(option_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-218-BB-02` | Phân hoạch | instance: P2 | instance.answers.exists() trả về True; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Ném ValidationError("You cannot delete an option object that has been used in answers."); không xóa log và không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_218_AnswerOptionViewSet_perform_destroy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_218_AnswerOptionViewSet_perform_destroy.py
"""V2-218 (AnswerOptionViewSet.perform_destroy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api.views import question as question_module

from pretalx.api.views.mixins import PretalxViewSetMixin

from pretalx.api.views.question import AnswerOptionViewSet

pytestmark = pytest.mark.unit

def _make_option(has_answers):
    answers = SimpleNamespace(exists=MagicMock(return_value=has_answers))
    logs = MagicMock()
    return SimpleNamespace(
        answers=answers,
        logged_actions=MagicMock(return_value=logs),
    ), logs

def test_V2_218_BB_01(monkeypatch):
    atomic_mock = MagicMock(side_effect=lambda: nullcontext())
    sentinel = object()
    super_destroy = MagicMock(return_value=sentinel)
    monkeypatch.setattr(question_module.transaction, "atomic", atomic_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)
    option_obj, logs = _make_option(has_answers=False)

    result = view.perform_destroy(option_obj)

    assert result is sentinel
    atomic_mock.assert_called_once()
    option_obj.logged_actions.assert_called_once()
    logs.delete.assert_called_once()
    super_destroy.assert_called_once_with(option_obj)

def test_V2_218_BB_02(monkeypatch):
    atomic_mock = MagicMock(side_effect=lambda: nullcontext())
    super_destroy = MagicMock()
    monkeypatch.setattr(question_module.transaction, "atomic", atomic_mock)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = AnswerOptionViewSet.__new__(AnswerOptionViewSet)
    option_obj, logs = _make_option(has_answers=True)

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an option object that has been used in answers.",
    ):
        view.perform_destroy(option_obj)

    atomic_mock.assert_not_called()
    logs.delete.assert_not_called()
    super_destroy.assert_not_called()
```
