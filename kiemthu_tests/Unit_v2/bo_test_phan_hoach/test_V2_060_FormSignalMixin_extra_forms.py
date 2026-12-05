"""V2-060 (FormSignalMixin.extra_forms) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `signal.send_robust(...)` responses, `self.extra_forms_signal`, `self.request` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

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
