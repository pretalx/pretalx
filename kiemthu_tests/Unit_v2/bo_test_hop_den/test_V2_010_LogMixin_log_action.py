"""V2-010 (LogMixin.log_action) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): old_data/new_data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._state.adding / self.pk, action, data, person/orga/content_object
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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.django_db
def test_U032_BB_01():
    sub = SubmissionFactory()
    log = sub.log_action(".update")
    assert log.action_type == "pretalx.submission.update"
    assert log.content_object == sub
    assert log.person is None
    assert log.data is None
    assert log.is_orga_action is False

@pytest.mark.django_db
def test_U032_BB_02():
    sub = SubmissionFactory()
    user = UserFactory()
    log = sub.log_action(
        "pretalx.submission.update",
        data={"note": "x"},
        old_data={"title": "A"},
        new_data={"title": "B"},
        person=user,
        orga=True,
    )
    assert log.action_type == "pretalx.submission.update"
    assert log.person == user
    assert log.is_orga_action is True
    assert log.event_id == sub.event_id
    assert log.data == {"note": "x", "changes": {"title": {"old": "A", "new": "B"}}}

@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: thay đổi đối số đầu vào của caller", strict=True)
def test_U032_BB_03():
    sub = SubmissionFactory()
    review = ReviewFactory(submission=sub)
    d = {"api_key": "abc", "password": ""}
    log = sub.log_action("pretalx.review.create", data=d, content_object=review)
    assert log.content_object == review
    assert log.data == {"api_key": "********", "password": ""}
    assert d == {"api_key": "abc", "password": ""}

@pytest.mark.django_db
def test_U032_BB_04():
    sub = Submission(title="x")
    assert sub.log_action("pretalx.submission.create") is None
    assert ActivityLog.objects.count() == 0

def test_U032_BB_05():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = "abc"

    assert Dummy().log_action("x.y") is None

def test_U032_BB_06():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = 1
        log_prefix = None

    assert Dummy().log_action(".update") is None

@pytest.mark.django_db
def test_U032_BB_07():
    sub = SubmissionFactory()
    with pytest.raises(TypeError, match="Logged data should always be a dictionary, not <class 'list'>."):
        sub.log_action(".update", data=["x"])

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
