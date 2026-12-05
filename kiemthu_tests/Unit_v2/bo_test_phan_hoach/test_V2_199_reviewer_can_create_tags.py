"""V2-199 (reviewer_can_create_tags) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Input [user, obj] → event.active_review_phase, Input [user, obj] → phase.can_tag_submissions (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U398 (reviewer_can_create_tags) — Bộ test Phân hoạch
import pytest
from django.contrib.auth.models import AnonymousUser
from pretalx.submission.rules import (
    can_be_removed,
    can_view_reviewer_names,
    reviewer_can_create_tags,
)
from tests.factories import SubmissionFactory
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _submission(**phase):
    sub = SubmissionFactory()
    if phase:
        sub.event.active_review_phase.__dict__.update(phase)
    else:
        sub.event.review_phases.update(is_active=False)
    return sub


@pytest.mark.django_db
@pytest.mark.parametrize(
    "phase, expected",
    [({}, False), ({"can_tag_submissions": "create_tags"}, True), ({"can_tag_submissions": "use_tags"}, False)],
    ids=["U398-BB-01", "U398-BB-02", "U398-BB-03"],
)
def test_reviewer_can_create_tags(phase, expected):
    assert reviewer_can_create_tags(AnonymousUser(), _submission(**phase)) is expected
