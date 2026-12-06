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
