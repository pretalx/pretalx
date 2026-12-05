"""V2-116 (collect_signal) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `signal` (kết quả `send_robust(**kwargs)`), `kwargs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-116 (collect_signal) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.orga.context_processors import collect_signal

pytestmark = pytest.mark.unit


def _make_signal(responses):
    calls = []

    def send_robust(**kwargs):
        calls.append(kwargs)
        return responses

    return SimpleNamespace(send_robust=send_robust, calls=calls)


def test_V2_116_BB_01():
    sig = _make_signal([])
    assert collect_signal(sig, {}) == []
    assert sig.calls == [{}]


def test_V2_116_BB_02():
    sig = _make_signal([("r1", {"label": "A"}), ("r2", "item")])
    assert collect_signal(sig, {"sender": "ev"}) == [{"label": "A"}, "item"]
    assert sig.calls == [{"sender": "ev"}]


def test_V2_116_BB_03():
    sig = _make_signal([("r1", ["a", ValueError("err"), "b"])])
    assert collect_signal(sig, {}) == ["a", "b"]


def test_V2_116_BB_04():
    sig = _make_signal([("r1", RuntimeError("boom"))])
    assert collect_signal(sig, {}) == []


def test_V2_116_BB_05():
    sig = _make_signal(
        [
            ("r1", "single"),
            ("r2", ["from_list", TypeError("bad")]),
            ("r3", ValueError("ignored")),
        ]
    )
    assert collect_signal(sig, {"k": 1}) == ["single", "from_list"]
    assert sig.calls == [{"k": 1}]


def test_V2_116_BB_06():
    sig = _make_signal([])
    with pytest.raises(TypeError):
        collect_signal(sig, None)
