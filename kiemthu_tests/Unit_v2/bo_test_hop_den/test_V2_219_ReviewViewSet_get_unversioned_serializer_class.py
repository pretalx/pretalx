"""V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

from pretalx.api.views.review import ReviewViewSet

pytestmark = pytest.mark.unit

def _call_with_method(method):
    view = SimpleNamespace(request=SimpleNamespace(method=method))
    return ReviewViewSet.get_unversioned_serializer_class(view)

def test_V2_219_BB_01():
    assert _call_with_method("GET") is ReviewSerializer

def test_V2_219_BB_02():
    assert _call_with_method("OPTIONS") is ReviewSerializer

def test_V2_219_BB_03():
    assert _call_with_method("POST") is ReviewWriteSerializer

def test_V2_219_BB_04():
    assert _call_with_method("PATCH") is ReviewWriteSerializer
