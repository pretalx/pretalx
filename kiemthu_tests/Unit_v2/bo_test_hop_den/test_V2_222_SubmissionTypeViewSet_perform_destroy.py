"""V2-222 (SubmissionTypeViewSet.perform_destroy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance (trạng thái cho phép xoá & ràng buộc DB)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db.models.deletion import ProtectedError

from rest_framework import serializers

from pretalx.api.views import submission as submission_views

from pretalx.api.views.submission import PretalxViewSetMixin, SubmissionTypeViewSet

pytestmark = pytest.mark.unit

def test_v2_222_bb_01_deletable_calls_super(monkeypatch):
    destroyed = []
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )
    monkeypatch.setattr(
        PretalxViewSetMixin,
        "perform_destroy",
        lambda self, instance: destroyed.append(instance),
    )
    view = object.__new__(SubmissionTypeViewSet)
    instance = SimpleNamespace(pk=1)

    result = view.perform_destroy(instance)

    assert result is None
    assert destroyed == [instance]

def test_v2_222_bb_02_in_use_raises_validation_error(monkeypatch):
    destroyed = []
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: False
    )
    monkeypatch.setattr(
        PretalxViewSetMixin,
        "perform_destroy",
        lambda self, instance: destroyed.append(instance),
    )
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(
        serializers.ValidationError,
        match="This session type is in use in a proposal and cannot be deleted.",
    ):
        view.perform_destroy(SimpleNamespace(pk=2))

    assert destroyed == []

def test_v2_222_bb_03_protected_error_converted_to_validation_error(monkeypatch):
    monkeypatch.setattr(
        submission_views, "can_delete_submission_type", lambda instance: True
    )

    def raise_protected(self, instance):
        raise ProtectedError("protected", set())

    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", raise_protected)
    view = object.__new__(SubmissionTypeViewSet)

    with pytest.raises(
        serializers.ValidationError,
        match="This session type is in use in a proposal and cannot be deleted.",
    ) as exc_info:
        view.perform_destroy(SimpleNamespace(pk=3))

    assert isinstance(exc_info.value.__cause__, ProtectedError)
