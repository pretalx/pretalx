"""V2-248 (prompt_nonempty) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT): độ dài chuỗi nhập từ input(), số lần nhập rỗng liên tiếp từ input()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): prompt
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import builtins
import pytest
from pretalx.common.management.commands.init import prompt_nonempty

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_v2_248_bb_01_first_input_nonempty_stripped(monkeypatch):
    prompts = []
    answers = iter(["  admin@example.com  "])

    def fake_input(msg):
        prompts.append(msg)
        return next(answers)

    monkeypatch.setattr(builtins, "input", fake_input)
    assert prompt_nonempty("Email: ") == "admin@example.com"
    assert prompts == ["Email: "]

def test_v2_248_bb_02_empty_prompt_string(monkeypatch):
    prompts = []

    def fake_input(msg):
        prompts.append(msg)
        return "ok"

    monkeypatch.setattr(builtins, "input", fake_input)
    assert prompt_nonempty("") == "ok"
    assert prompts == [""]

def test_v2_248_bb_03_whitespace_first_then_valid(monkeypatch):
    prompts = []
    answers = iter(["   ", "pretalx"])

    def fake_input(msg):
        prompts.append(msg)
        return next(answers)

    monkeypatch.setattr(builtins, "input", fake_input)
    assert prompt_nonempty("Name: ") == "pretalx"
    assert prompts == [
        "Name: ",
        "This value is required, please enter some value to proceed: ",
    ]

@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: dòng 32 thiếu .strip() khi nhập lại nên chuỗi chỉ gồm khoảng trắng vẫn thoát vòng lặp",
)
def test_v2_248_bb_04_whitespace_only_on_retry_should_reprompt(monkeypatch):
    answers = iter(["", "   ", "valid"])
    monkeypatch.setattr(builtins, "input", lambda _msg: next(answers))
    assert prompt_nonempty("Name: ") == "valid"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    ("inputs", "expected_calls"),
    [
        (["a"], 1),
        (["", "a"], 2),
        (["", "", "a"], 3),
    ],
)
def test_v2_248_bva_loop_iterations(monkeypatch, inputs, expected_calls):
    prompts = []
    answers = iter(inputs)

    def fake_input(msg):
        prompts.append(msg)
        return next(answers)

    monkeypatch.setattr(builtins, "input", fake_input)
    assert prompt_nonempty("P: ") == "a"
    assert len(prompts) == expected_calls

def test_v2_248_bb_08_near_boundary_two_char_input(monkeypatch):
    prompts = []

    def fake_input(msg):
        prompts.append(msg)
        return "ab"

    monkeypatch.setattr(builtins, "input", fake_input)
    assert prompt_nonempty("P: ") == "ab"
    assert len(prompts) == 1
