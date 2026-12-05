"""V2-010 (LogMixin.log_action) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: old_data/new_data (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U032 (LogMixin.log_action) — Bộ test Biên & Cận biên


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
def test_U032_BB_08():
    sub = SubmissionFactory()
    assert sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "A"}) is None


@pytest.mark.django_db
def test_U032_BB_09():
    sub = SubmissionFactory()
    log = sub.log_action(".update", data={"note": "x"}, old_data={"t": "A"}, new_data={"t": "A"})
    assert log.data == {"note": "x"}


@pytest.mark.django_db
def test_U032_BB_10():
    sub = SubmissionFactory()
    log = sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "B"})
    assert log.data == {"changes": {"title": {"old": "A", "new": "B"}}}
