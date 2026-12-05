"""V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): signal.send_robust(...) responses, `signal.send_robust(...)` responses
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.extra_forms_signal, self.request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_view(signal_path, request_obj, form_kwargs=None):
    class _DummyView(FormSignalMixin):
        extra_forms_signal = signal_path

        def get_form_kwargs(self):
            return dict(form_kwargs or {})

    view = _DummyView()
    view.request = request_obj
    return view

def _patch_signal(monkeypatch, responses):
    captured = []

    def _send_robust(**kw):
        captured.append(kw)
        return list(responses)

    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda path: SimpleNamespace(send_robust=_send_robust),
    )
    return captured

def test_V2_060_BB_01_no_signal_returns_empty():
    view = _make_view(None, SimpleNamespace())
    assert view.extra_forms == []

def test_V2_060_BB_02_list_response_with_event(monkeypatch):
    captured = _patch_signal(monkeypatch, [(object(), ["f1", "f2"])])
    ev = object()
    view = _make_view("fake.signal", SimpleNamespace(event=ev), {"prefix": "p"})
    assert view.extra_forms == ["f1", "f2"]
    assert captured[0]["sender"] is ev
    assert captured[0]["prefix"] == "p"

def test_V2_060_BB_03_single_form_without_event(monkeypatch):
    captured = _patch_signal(monkeypatch, [(object(), "single_form")])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == ["single_form"]
    assert captured[0]["sender"] is None

def test_V2_060_BB_04_none_response_ignored(monkeypatch):
    _patch_signal(monkeypatch, [(object(), None)])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == []

def test_V2_060_BB_05_exception_response_ignored(monkeypatch):
    _patch_signal(monkeypatch, [(object(), RuntimeError("boom")), (object(), "ok_form")])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == ["ok_form"]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
