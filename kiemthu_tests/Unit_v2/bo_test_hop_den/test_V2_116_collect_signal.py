"""V2-116 (collect_signal) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): danh sách phản hồi từ signal.send_robust, danh sách giá trị trong một response dạng list
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.context_processors import collect_signal

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_signal_bva(responses):
    return SimpleNamespace(send_robust=lambda **kwargs: responses)

def test_V2_116_BB_07():
    assert collect_signal(_make_signal_bva([]), {}) == []

def test_V2_116_BB_08():
    assert collect_signal(_make_signal_bva([("r1", "only")]), {}) == ["only"]

def test_V2_116_BB_09():
    assert collect_signal(_make_signal_bva([("r1", "first"), ("r2", "second")]), {}) == [
        "first",
        "second",
    ]

def test_V2_116_BB_10():
    assert collect_signal(_make_signal_bva([("r1", [])]), {}) == []

def test_V2_116_BB_11():
    assert collect_signal(_make_signal_bva([("r1", ["x"])]), {}) == ["x"]

def test_V2_116_BB_12():
    assert collect_signal(_make_signal_bva([("r1", ["x", KeyError("k")])]), {}) == ["x"]
