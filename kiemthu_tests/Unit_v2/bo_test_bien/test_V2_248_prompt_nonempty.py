"""V2-248 (prompt_nonempty) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: dữ liệu nhập từ `input()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-248 (prompt_nonempty) — Bộ test Biên & Cận biên
import builtins
import pytest
from pretalx.common.management.commands.init import prompt_nonempty

pytestmark = pytest.mark.unit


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
