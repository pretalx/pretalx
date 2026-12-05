"""V2-251 (ActivityLog.detail_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.pk
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
