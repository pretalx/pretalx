# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-381` (`replace_question_options`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_381_replace_question_options.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách lựa chọn (`options_data`) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0 phần tử (không thể < 0), 1 phần tử, 2 phần tử |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Câu hỏi (`question`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Câu hỏi (`question`) | P1: đối tượng câu hỏi có `options.all().delete()` và `options.create(...)` hợp lệ | — |
| Danh sách lựa chọn (`options_data`) | P1: danh sách rỗng `[]`; P2: danh sách có ≥ 1 từ điển thuộc tính hợp lệ (`answer`, tùy chọn `position`, `identifier`) | I1: `None` (không thể lặp -> `TypeError`) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-381-BB-01` | Phân hoạch | question: P1; options_data: P1 | transaction.atomic được stub | replace_question_options(question=q, options_data=[]) | Gọi q.options.all().delete(), không gọi q.options.create, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-02` | Phân hoạch | question: P1; options_data: P2 | transaction.atomic được stub | replace_question_options(question=q, options_data=[{"answer": "Yes", "position": 0}, {"answer": "No", "position": 1, "identifier": "no"}]) | Xóa cũ trước, sau đó gọi q.options.create 2 lần đúng tham số theo thứ tự, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-03` | Phân hoạch | question: P1; options_data: I1 | transaction.atomic được stub | replace_question_options(question=q, options_data=None) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-04` | Biên | số phần tử options_data = 0 (không thể < 0) | transaction.atomic được stub | options_data=[] | Gọi delete() 1 lần, create() 0 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-05` | Cận biên | số phần tử options_data = 1 | transaction.atomic được stub | options_data=[{"answer": "A"}] | Gọi delete() 1 lần, create(answer="A") 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-06` | Cận biên | số phần tử options_data = 2 | transaction.atomic được stub | options_data=[{"answer": "A"}, {"answer": "B"}] | Gọi delete() 1 lần, create 2 lần theo đúng thứ tự "A", "B" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_381_replace_question_options.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_381_replace_question_options.py
"""V2-381 (replace_question_options) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách lựa chọn (options_data): Số lượng phần tử (ε = 1), nom = 3 lựa chọn, biên = 0 (không thể < 0), 1, 2
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Câu hỏi (question)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock, call
import pytest
from pretalx.submission.domain import question as question_mod
from pretalx.submission.domain.question import replace_question_options

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_question():
    events = []
    delete_mock = MagicMock(side_effect=lambda: events.append("delete"))
    create_mock = MagicMock(side_effect=lambda **kw: events.append(("create", kw)))
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock, events

def test_V2_381_BB_01_empty_options_deletes_only(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock, _ = _make_question()

    result = replace_question_options(question=question, options_data=[])
    assert result is None
    delete_mock.assert_called_once_with()
    create_mock.assert_not_called()

def test_V2_381_BB_02_multiple_options_replaces_in_order(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock, events = _make_question()
    data = [
        {"answer": "Yes", "position": 0},
        {"answer": "No", "position": 1, "identifier": "no"},
    ]

    result = replace_question_options(question=question, options_data=data)
    assert result is None
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [
        call(answer="Yes", position=0),
        call(answer="No", position=1, identifier="no"),
    ]
    assert events[0] == "delete"

def test_V2_381_BB_03_none_options_data_raises_type_error(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, _, _, _ = _make_question()

    with pytest.raises(TypeError):
        replace_question_options(question=question, options_data=None)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_question_bva():
    delete_mock = MagicMock()
    create_mock = MagicMock()
    options = SimpleNamespace(
        all=MagicMock(return_value=SimpleNamespace(delete=delete_mock)),
        create=create_mock,
    )
    return SimpleNamespace(options=options), delete_mock, create_mock

def test_V2_381_BB_04_zero_options_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question_bva()

    replace_question_options(question=question, options_data=[])
    delete_mock.assert_called_once_with()
    assert create_mock.call_count == 0

def test_V2_381_BB_05_one_option_near_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question_bva()

    replace_question_options(question=question, options_data=[{"answer": "A"}])
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [call(answer="A")]

def test_V2_381_BB_06_two_options_near_boundary(monkeypatch):
    monkeypatch.setattr(question_mod.transaction, "atomic", nullcontext)
    question, delete_mock, create_mock = _make_question_bva()

    replace_question_options(
        question=question, options_data=[{"answer": "A"}, {"answer": "B"}]
    )
    delete_mock.assert_called_once_with()
    assert create_mock.call_args_list == [call(answer="A"), call(answer="B")]
```
