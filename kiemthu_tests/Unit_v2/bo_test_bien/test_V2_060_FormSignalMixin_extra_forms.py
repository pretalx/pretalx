"""V2-060 (FormSignalMixin.extra_forms) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `signal.send_robust(...)` responses (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

pytestmark = pytest.mark.unit


def _run(monkeypatch, responses):
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda path: SimpleNamespace(send_robust=lambda **kw: list(responses)),
    )

    class _DummyView(FormSignalMixin):
        extra_forms_signal = "fake.signal"

        def get_form_kwargs(self):
            return {}

    view = _DummyView()
    view.request = SimpleNamespace()
    return view.extra_forms


def test_V2_060_BB_06_responses_len_0(monkeypatch):
    assert _run(monkeypatch, []) == []


def test_V2_060_BB_07_responses_len_1(monkeypatch):
    assert _run(monkeypatch, [(object(), "f1")]) == ["f1"]


def test_V2_060_BB_08_responses_len_2(monkeypatch):
    assert _run(monkeypatch, [(object(), "f1"), (object(), "f2")]) == ["f1", "f2"]


def test_V2_060_BB_09_response_list_len_0(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == []


def test_V2_060_BB_10_response_list_len_1(monkeypatch):
    assert _run(monkeypatch, [(object(), ["f1"])]) == ["f1"]


def test_V2_060_BB_11_response_list_len_2(monkeypatch):
    assert _run(monkeypatch, [(object(), ["f1", "f2"])]) == ["f1", "f2"]
