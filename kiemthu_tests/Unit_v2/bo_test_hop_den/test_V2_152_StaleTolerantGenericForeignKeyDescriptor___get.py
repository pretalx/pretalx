"""V2-152 (StaleTolerantGenericForeignKeyDescriptor.__get__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, content type của instance, instance._state.fetch_mode
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.db import models

from pretalx.common.models import ActivityLog
from pretalx.common.models.fields import StaleTolerantGenericForeignKeyDescriptor
from pretalx.submission.models import Submission


def _stub_content_type(monkeypatch, model_cls, target_obj=None):
    ct = SimpleNamespace(
        model_class=lambda: model_cls,
        get_object_for_this_type=lambda using=None, pk=None: target_obj,
    )
    monkeypatch.setattr(
        ActivityLog.content_object.field,
        "get_content_type",
        lambda id=None, obj=None, using=None: ct,
    )
    return ct


def test_V2_152_BB_01():
    assert isinstance(ActivityLog.content_object, StaleTolerantGenericForeignKeyDescriptor)


def test_V2_152_BB_02(monkeypatch):
    sub = Submission(pk=10, title="Talk")
    _stub_content_type(monkeypatch, Submission, target_obj=sub)
    log = ActivityLog(content_type_id=5, object_id=sub.pk, action_type="x")
    assert log.content_object == sub


def test_V2_152_BB_03():
    log = ActivityLog(content_type_id=None, object_id=1, action_type="x")
    assert log.content_object is None


def test_V2_152_BB_04(monkeypatch):
    sub = Submission(pk=10, title="Talk")
    _stub_content_type(monkeypatch, Submission, target_obj=sub)
    log = ActivityLog(content_type_id=5, object_id=sub.pk, action_type="x")
    log._state.fetch_mode = models.FETCH_RAISE
    assert log.content_object == sub
    assert log._state.fetch_mode is models.FETCH_RAISE


def test_V2_152_BB_05(monkeypatch):
    _stub_content_type(monkeypatch, None)
    log = ActivityLog(content_type_id=999, object_id=1, action_type="x")
    assert log.content_object is None
    assert ActivityLog.content_object.field.get_cached_value(log) is None
