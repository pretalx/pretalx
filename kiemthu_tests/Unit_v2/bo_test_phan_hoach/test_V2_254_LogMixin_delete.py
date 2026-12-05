"""V2-254 (LogMixin.delete) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: skip_log, self.log_parent, self.log_prefix, log_kwargs (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U185 (LogMixin.delete) — Bộ test Phân hoạch
from types import SimpleNamespace
from uuid import UUID
import pytest
from django.db import models
from i18nfield.strings import LazyI18nString
from pretalx.common.models import ActivityLog
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys
from pretalx.person.models import ProfilePicture
from pretalx.submission.models import Submission
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SubmissionFactory,
    TrackFactory,
    UserFactory,
)


@pytest.mark.django_db
def test_U185_BB_01(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    res = opt.delete()
    assert isinstance(res, tuple)
    spy.assert_called_once_with("pretalx.question.option.delete")


@pytest.mark.django_db
def test_U185_BB_02(mocker):
    opt = AnswerOptionFactory()
    user = UserFactory()
    spy = mocker.spy(opt.question, "log_action")
    opt.delete(log_kwargs={"person": user, "orga": True})
    spy.assert_called_once_with("pretalx.question.option.delete", person=user, orga=True)


@pytest.mark.django_db
def test_U185_BB_03(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    opt.delete(skip_log=True)
    spy.assert_not_called()


@pytest.mark.django_db
def test_U185_BB_04():
    sub = SubmissionFactory()
    sub.delete()


@pytest.mark.django_db
def test_U185_BB_05(mocker):
    opt = AnswerOptionFactory()
    mocker.patch.object(type(opt), "log_parent", new_callable=mocker.PropertyMock, return_value=object())
    opt.delete()


@pytest.mark.django_db
def test_U185_BB_06(mocker):
    opt = AnswerOptionFactory()
    spy = mocker.spy(opt.question, "log_action")
    mocker.patch.object(opt, "log_prefix", None)
    opt.delete()
    spy.assert_not_called()
