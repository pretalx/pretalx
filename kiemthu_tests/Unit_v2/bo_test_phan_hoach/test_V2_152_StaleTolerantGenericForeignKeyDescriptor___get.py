# U206 (StaleTolerantGenericForeignKeyDescriptor.__get__) — Bộ test Phân hoạch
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
