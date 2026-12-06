"""V2-346 (OrganiserDetail.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_administrator, request.organiser
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.ui import Button, LinkButton
from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import OrganiserDetail


def _get_context(monkeypatch, *, is_administrator, organiser=None, has_organiser_attr=True):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    view = OrganiserDetail()
    request = SimpleNamespace(
        user=SimpleNamespace(
            is_administrator=is_administrator,
            has_perm=lambda *a: True,
        ),
    )
    if has_organiser_attr:
        request.organiser = organiser
    view.request = request
    return view.get_context_data()


def test_V2_346_BB_01(monkeypatch):
    organiser = SimpleNamespace(
        orga_urls=SimpleNamespace(delete="/orga/organiser/demo/delete/")
    )
    context = _get_context(
        monkeypatch, is_administrator=True, organiser=organiser
    )
    extra = context["submit_buttons_extra"]
    assert len(extra) == 1 and isinstance(extra[0], LinkButton)
    assert extra[0].href == organiser.orga_urls.delete
    buttons = context["submit_buttons"]
    assert len(buttons) == 1 and isinstance(buttons[0], Button)


def test_V2_346_BB_02(monkeypatch):
    organiser = SimpleNamespace(
        orga_urls=SimpleNamespace(delete="/orga/organiser/demo/delete/")
    )
    context = _get_context(
        monkeypatch, is_administrator=False, organiser=organiser
    )
    assert "submit_buttons_extra" not in context
    assert len(context["submit_buttons"]) == 1
    assert isinstance(context["submit_buttons"][0], Button)


def test_V2_346_BB_03(monkeypatch):
    context = _get_context(
        monkeypatch, is_administrator=True, has_organiser_attr=False
    )
    assert "submit_buttons_extra" not in context
    assert len(context["submit_buttons"]) == 1
    assert isinstance(context["submit_buttons"][0], Button)
