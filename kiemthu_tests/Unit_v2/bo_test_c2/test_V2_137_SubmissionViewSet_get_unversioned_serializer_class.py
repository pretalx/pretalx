from types import SimpleNamespace

from pretalx.api.serializers.submission import (
    SubmissionOrgaSerializer,
    SubmissionReviewerSerializer,
    SubmissionSerializer,
)
from pretalx.api.views.submission import SubmissionViewSet


def test_V2_137_C2_branch_L223_true():
    """Phủ nhánh L223->L224 (if self.can_change_submissions: Đúng)."""
    view = SimpleNamespace(can_change_submissions=True, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionOrgaSerializer


def test_V2_137_C2_branch_L223_false_L225_true():
    """Phủ nhánh L223->L225 (Sai) và L225->L226 (if self.is_orga: Đúng)."""
    view = SimpleNamespace(can_change_submissions=False, is_orga=True)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionReviewerSerializer


def test_V2_137_C2_branch_L223_false_L225_false():
    """Phủ nhánh L223->L225 (Sai) và L225->L227 (if self.is_orga: Sai)."""
    view = SimpleNamespace(can_change_submissions=False, is_orga=False)
    assert SubmissionViewSet.get_unversioned_serializer_class(view) is SubmissionSerializer
