"""V2-347 (ReviewSubmissionDelete.action_object_name) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, Quan hệ self.object.user vs self.request.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.views.review import ReviewSubmissionDelete

pytestmark = pytest.mark.unit

def test_V2_347_BB_01_other_users_review_returns_named_review():
    author = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")
    current_user = SimpleNamespace(pk=2, get_display_name=lambda: "Bob")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=author)
    view.request = SimpleNamespace(user=current_user)

    assert str(view.action_object_name()) == "Alice's review"

def test_V2_347_BB_02_own_review_returns_your_review():
    same_user = SimpleNamespace(pk=1, get_display_name=lambda: "Alice")

    view = ReviewSubmissionDelete()
    view.object = SimpleNamespace(user=same_user)
    view.request = SimpleNamespace(user=same_user)

    assert str(view.action_object_name()) == "Your review"

def test_V2_347_BB_03_missing_object_returns_your_review():
    view = ReviewSubmissionDelete()
    view.object = None
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))

    assert str(view.action_object_name()) == "Your review"
