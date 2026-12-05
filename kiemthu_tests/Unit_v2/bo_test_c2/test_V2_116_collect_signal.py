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
