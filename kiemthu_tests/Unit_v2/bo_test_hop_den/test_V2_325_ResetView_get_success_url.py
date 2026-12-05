"""V2-325 (ResetView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.urls import reverse

from pretalx.orga.views.auth import ResetView

def test_v2_325_bb_01_with_event():
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(slug="democon")))

    assert ResetView.get_success_url(view) == reverse(
        "orga:event.login", kwargs={"event": "democon"}
    )

def test_v2_325_bb_02_with_event_none():
    view = SimpleNamespace(request=SimpleNamespace(event=None))

    assert ResetView.get_success_url(view) == reverse("orga:login")

def test_v2_325_bb_03_without_event_attr():
    view = SimpleNamespace(request=SimpleNamespace())

    assert ResetView.get_success_url(view) == reverse("orga:login")
