"""V2-253 (drop_sensitive_keys) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: độ sâu lồng (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U232 (drop_sensitive_keys) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('data, expected', [({'name': 'A', 'password': 'x'}, {'name': 'A'}), ({'mail': {'password': 'x', 'host': 'h'}}, {'mail': {'host': 'h'}}), ({'a': {'b': {'secret': 1, 'c': 2}}}, {'a': {'b': {'c': 2}}})], ids=['U232-BB-05', 'U232-BB-06', 'U232-BB-07'])
def test_drop_sensitive_keys(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None
