"""V2-200 (can_view_reviewer_names) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [user, obj] → event.active_review_phase, Input [user, obj] → phase.can_see_reviewer_names
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.contrib.auth.models import AnonymousUser

from pretalx.submission.rules import can_view_reviewer_names


def _submission(**phase):
    active_phase = SimpleNamespace(**phase) if phase else None
    return SimpleNamespace(event=SimpleNamespace(active_review_phase=active_phase))


@pytest.mark.parametrize(
    "phase, expected",
    [({}, False), ({"can_see_reviewer_names": True}, True), ({"can_see_reviewer_names": False}, False)],
    ids=["V2-200-BB-01", "V2-200-BB-02", "V2-200-BB-03"],
)
def test_can_view_reviewer_names(phase, expected):
    assert can_view_reviewer_names(AnonymousUser(), _submission(**phase)) is expected
