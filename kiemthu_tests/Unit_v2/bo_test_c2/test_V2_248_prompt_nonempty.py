# V2-248 (prompt_nonempty) — Bộ test Hộp trắng (C2)
import builtins
import pytest
from pretalx.common.management.commands.init import prompt_nonempty

pytestmark = pytest.mark.unit


def test_v2_248_c2_loop_zero_times(monkeypatch):
    """Phủ nhánh 2: L31→L33 (Sai ngay lần đầu, 0 lần lặp)."""
    monkeypatch.setattr(builtins, "input", lambda _msg: "hello")
    assert prompt_nonempty("Enter: ") == "hello"


def test_v2_248_c2_loop_once(monkeypatch):
    """Phủ nhánh 1 & 2: L31→L32 (Đúng 1 lần) rồi L31→L33 (Sai)."""
    answers = iter(["", "world"])
    monkeypatch.setattr(builtins, "input", lambda _msg: next(answers))
    assert prompt_nonempty("Enter: ") == "world"


def test_v2_248_c2_loop_twice(monkeypatch):
    """Phủ vòng lặp while 2 lần: L31→L32 hai lần rồi L31→L33."""
    answers = iter(["   ", "", "done"])
    monkeypatch.setattr(builtins, "input", lambda _msg: next(answers))
    assert prompt_nonempty("Enter: ") == "done"
