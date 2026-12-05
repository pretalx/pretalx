"""V2-388 (ReviewScoreCategory.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_independent, _state.adding, category non-independent khác trong event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.core.exceptions import ValidationError

from pretalx.submission.models import ReviewScoreCategory

from tests.factories import EventFactory, ReviewScoreCategoryFactory

from tests.factories import EventFactory

@pytest.fixture
def event(db):
    return EventFactory()

@pytest.fixture
def event(db):
    event = EventFactory()
    event.score_categories.all().delete()
    return event

def test_U308_BB_01(event):
    cat = ReviewScoreCategoryFactory(event=event, is_independent=False)
    cat.clean()

def test_U308_BB_02(event):
    ReviewScoreCategory(event=event, name="New", is_independent=True).clean()

def test_U308_BB_03(event):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    ReviewScoreCategoryFactory(event=event, is_independent=False)
    c1.is_independent = True
    c1.clean()

def test_U308_BB_04(event):
    c1 = ReviewScoreCategoryFactory(event=event, is_independent=False)
    c1.is_independent = True
    with pytest.raises(ValidationError) as exc:
        c1.clean()
    assert exc.value.messages == ["You need to keep at least one non-independent score category!"]
