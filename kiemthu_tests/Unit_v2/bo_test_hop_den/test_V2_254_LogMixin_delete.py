"""V2-254 (LogMixin.delete) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_log, self.log_parent, self.log_prefix, log_kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
