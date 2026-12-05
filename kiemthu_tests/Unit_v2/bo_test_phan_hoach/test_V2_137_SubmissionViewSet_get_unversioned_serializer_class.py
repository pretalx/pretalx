"""V2-137 (SubmissionViewSet.get_unversioned_serializer_class) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.can_change_submissions`, `self.is_orga` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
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
