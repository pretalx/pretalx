"""V2-251 (ActivityLog.detail_url) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `self.pk` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-251 (ActivityLog.detail_url) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.urls import NoReverseMatch, reverse
from pretalx.common.models.log import ActivityLog

pytestmark = pytest.mark.unit


def test_v2_251_bb_01_with_event():
    self_stub = SimpleNamespace(event=SimpleNamespace(slug="demo"), pk=42)
    assert ActivityLog.detail_url.func(self_stub) == reverse(
        "orga:event.history.detail", kwargs={"event": "demo", "pk": 42}
    )


def test_v2_251_bb_02_without_event():
    self_stub = SimpleNamespace(event=None, pk=7)
    assert ActivityLog.detail_url.func(self_stub) == reverse(
        "orga:admin.log.detail", kwargs={"pk": 7}
    )


def test_v2_251_bb_03_invalid_pk_none_raises_no_reverse_match():
    self_stub = SimpleNamespace(event=None, pk=None)
    with pytest.raises(NoReverseMatch):
        ActivityLog.detail_url.func(self_stub)
