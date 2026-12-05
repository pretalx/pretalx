"""V2-325 (ResetView.get_success_url) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.request.event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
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
