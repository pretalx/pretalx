"""V2-351 (SubmissionDelete.action_object_name) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): use_confirm_dialog (HX-Request và HX-Target)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.test import RequestFactory

from pretalx.orga.views.submission import SubmissionDelete

DIALOG_HEADERS = {"HX-Request": "true", "HX-Target": "dialog-action-confirm-content"}


@pytest.mark.parametrize(
    "headers, expected",
    [
        (DIALOG_HEADERS, "My Talk"),
        (None, ""),
        ({"HX-Request": "true", "HX-Target": "main"}, ""),
    ],
    ids=["V2-351-BB-01", "V2-351-BB-02", "V2-351-BB-03"],
)
def test_action_object_name(headers, expected):
    request = RequestFactory().get("/", headers=headers or {})
    view = SubmissionDelete()
    view.request = request
    view.object = SimpleNamespace(title="My Talk")
    assert view.action_object_name == expected
