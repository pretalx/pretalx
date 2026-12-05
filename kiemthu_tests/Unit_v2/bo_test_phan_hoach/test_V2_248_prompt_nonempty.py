"""V2-248 (prompt_nonempty) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: dữ liệu nhập từ `input()`, `prompt` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-248 (prompt_nonempty) — Bộ test Phân hoạch
import builtins
import pytest
from pretalx.common.management.commands.init import prompt_nonempty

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
