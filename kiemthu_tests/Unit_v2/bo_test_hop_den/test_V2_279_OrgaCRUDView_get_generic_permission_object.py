"""V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.request (thuộc tính organiser, khi self.event là None)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.views.generic import OrgaCRUDView

def test_V2_279_BB_01_returns_event_when_present():
    event = SimpleNamespace(slug="conf-2026")
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=event, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is event

def test_V2_279_BB_02_returns_request_organiser_when_event_none():
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is organiser

def test_V2_279_BB_03_returns_none_when_no_event_and_no_organiser():
    view = SimpleNamespace(event=None, request=SimpleNamespace())

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is None
