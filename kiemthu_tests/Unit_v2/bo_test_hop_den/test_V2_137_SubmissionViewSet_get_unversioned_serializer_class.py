"""V2-137 (SubmissionViewSet.get_unversioned_serializer_class) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.can_change_submissions, self.is_orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.submission import (
    SubmissionOrgaSerializer,
    SubmissionReviewerSerializer,
    SubmissionSerializer,
)

from pretalx.api.views.submission import SubmissionViewSet

def test_V2_137_BB_01_can_change_and_is_orga():
    view = SimpleNamespace(can_change_submissions=True, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer

def test_V2_137_BB_02_can_change_only():
    view = SimpleNamespace(can_change_submissions=True, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer

def test_V2_137_BB_03_is_orga_only():
    view = SimpleNamespace(can_change_submissions=False, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionReviewerSerializer

def test_V2_137_BB_04_public_user():
    view = SimpleNamespace(can_change_submissions=False, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionSerializer
