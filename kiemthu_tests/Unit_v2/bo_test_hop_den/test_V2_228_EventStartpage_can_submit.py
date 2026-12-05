"""V2-228 (EventStartpage.can_submit) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event.cfp.is_open_without_access_code, self.access_code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.views.event import EventStartpage

pytestmark = pytest.mark.unit

def _make_view(is_open, access_code):
    view = object.__new__(EventStartpage)
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            cfp=SimpleNamespace(is_open_without_access_code=is_open)
        )
    )
    view.access_code = access_code
    return view

def test_v2_228_bb_01_open_without_access_code_returns_true():
    view = _make_view(is_open=True, access_code=None)
    assert view.can_submit() is True

def test_v2_228_bb_02_closed_with_valid_access_code_returns_true():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True))
    assert view.can_submit() is True

def test_v2_228_bb_03_closed_with_invalid_access_code_returns_false():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False))
    assert view.can_submit() is False

def test_v2_228_bb_04_closed_without_access_code_returns_false():
    view = _make_view(is_open=False, access_code=None)
    assert view.can_submit() is False
