# U232 (drop_sensitive_keys) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('data, expected', [({'title': 4, 'mail': {'host': 'h'}}, {'title': 4, 'mail': {'host': 'h'}}), ({'smtp_password_hint': 1, 'client_secret': 2, 'api_key': 3, 'password': 'x'}, {}), ('plain', 'plain')], ids=['U232-BB-01', 'U232-BB-02', 'U232-BB-03'])
def test_drop_sensitive_keys(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None


@pytest.mark.xfail(reason="NGHI LỖI: không đệ quy vào list", strict=True)
def test_U232_BB_04():
    assert drop_sensitive_keys({"items": [{"password": "x"}]}) == {"items": [{}]}
