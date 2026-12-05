"""V2-152 (StaleTolerantGenericForeignKeyDescriptor.__get__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, content type của instance, instance._state.fetch_mode
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.contrib.contenttypes.models import ContentType

from django.db import models

from pretalx.common.models import ActivityLog

from pretalx.common.models.fields import StaleTolerantGenericForeignKeyDescriptor

from tests.factories import SubmissionFactory

def test_U206_BB_01():
    assert isinstance(ActivityLog.content_object, StaleTolerantGenericForeignKeyDescriptor)

@pytest.mark.django_db
def test_U206_BB_02():
    sub = SubmissionFactory()
    ct = ContentType.objects.get_for_model(sub)
    log = ActivityLog(content_type=ct, object_id=sub.pk, action_type="x")
    assert log.content_object == sub

@pytest.mark.django_db
def test_U206_BB_03():
    log = ActivityLog(content_type_id=None, object_id=1, action_type="x")
    assert log.content_object is None

@pytest.mark.django_db
def test_U206_BB_04():
    sub = SubmissionFactory()
    ct = ContentType.objects.get_for_model(sub)
    log = ActivityLog(content_type=ct, object_id=sub.pk, action_type="x")
    log._state.fetch_mode = models.FETCH_RAISE
    assert log.content_object == sub
    assert log._state.fetch_mode is models.FETCH_RAISE

@pytest.mark.django_db
def test_U206_BB_05():
    stale_ct = ContentType.objects.create(app_label="gone_plugin", model="gonemodel")
    log = ActivityLog(content_type=stale_ct, object_id=1, action_type="x")
    assert log.content_object is None
    assert ActivityLog.content_object.field.get_cached_value(log) is None
