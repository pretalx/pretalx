"""V2-355 (Anonymise.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.next_unanonymised, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.ui import Button

from pretalx.orga.views.submission import Anonymise

pytestmark = pytest.mark.unit

def _make_view(next_unanonymised):
    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = next_unanonymised
    return view

def test_V2_355_BB_01(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=None)
    ctx = view.get_context_data()

    assert len(ctx["submit_buttons"]) == 1
    btn = ctx["submit_buttons"][0]
    assert isinstance(btn, Button)
    assert btn.name == "action"
    assert btn.value == "save"

def test_V2_355_BB_02(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=SimpleNamespace(pk=7))
    ctx = view.get_context_data(extra="val")

    assert ctx["extra"] == "val"
    assert len(ctx["submit_buttons"]) == 2
    save_btn, next_btn = ctx["submit_buttons"]
    assert save_btn.name == "action" and save_btn.value == "save"
    assert next_btn.name == "action" and next_btn.value == "next"
    assert next_btn.color == "secondary"
    assert "Save and go to next unanonymised" in str(next_btn.label)
