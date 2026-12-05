# U232 (drop_sensitive_keys) — Bộ test Cận biên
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


@pytest.mark.parametrize('data, expected', [({'mail': {'password': 'x', 'host': 'h'}}, {'mail': {'host': 'h'}}), ({'a': {'b': {'secret': 1, 'c': 2}}}, {'a': {'b': {'c': 2}}})], ids=['U232-BB-06', 'U232-BB-07'])
def test_drop_sensitive_keys(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None
