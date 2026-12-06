# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-088` (`ReviewSubmission.get_success_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_088_ReviewSubmission_get_success_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.POST.get("review_submit") | P1: "save" → quay lại trang review bài hiện tại; P2: "skip_for_now" → chuyển bài tiếp theo và giữ [self.submission.pk] khi reset ignore; P3: "save_and_next" / None / giá trị khác → chuyển bài tiếp theo và reset ignore về [] | — |
| Self.request.session.get(key) | P1: None hoặc [] (chưa bỏ qua bài nào); P2: danh sách PK không rỗng trùng tập new_ignored; P3: danh sách PK không rỗng khác tập new_ignored | — |
| Unreviewed_submissions_for_user | P1: có bài chưa review ngoài ignored_submissions; P2: chỉ còn bài nằm trong ignored_submissions (tìm thấy lại sau khi reset ignore); P3: rỗng hoặc chỉ còn duy nhất self.submission khi skip_for_now | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-088-BB-01` | Phân hoạch | review_submit: P1 ("save") | submission.orga_urls.reviews="/orga/sub/1/reviews/" | POST={"review_submit": "save"}, session={} | Trả về "/orga/sub/1/reviews/", không gọi unreviewed_submissions_for_user, không ghi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-02` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 (None); unreviewed: P1 | unreviewed có bài PK=2 ("/orga/sub/2/reviews/") | POST={"review_submit": "save_and_next"}, session={} | session["ev_ignored_reviews"] == [], trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-03` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P3 ([1, 2]); unreviewed: P2 | unreviewed có bài PK=2, submission.pk=1 | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1, 2]} | Reset ignore về [1], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-04` | Phân hoạch | review_submit: P3 (None); session: P3 ([2]); unreviewed: P2 | unreviewed có bài PK=2 | POST={}, session={"ev_ignored_reviews": [2]} | Reset ignore về [], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-05` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P2 ([1]); unreviewed: P3 | unreviewed chỉ có bài PK=1 (submission.pk=1) | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1]} | set(new_ignored) == set(ignored), không truy vấn lại, gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-06` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 ([]); unreviewed: P3 (rỗng) | unreviewed rỗng | POST={"review_submit": "save_and_next"}, session={"ev_ignored_reviews": []} | session["ev_ignored_reviews"] == [], gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_088_ReviewSubmission_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_088_ReviewSubmission_get_success_url.py
"""V2-088 (ReviewSubmission.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.POST.get("review_submit"), self.request.session.get(key), unreviewed_submissions_for_user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import review as review_module

from pretalx.orga.views.review import ReviewSubmission

pytestmark = pytest.mark.unit

class FakeQuerySet:
    def __init__(self, items):
        self.items = list(items)
        self.exclude_calls = []

    def exclude(self, pk__in):
        excluded = set(pk__in)
        self.exclude_calls.append(list(pk__in))
        filtered = [item for item in self.items if item.pk not in excluded]
        return FakeQuerySet(filtered)

    def first(self):
        return self.items[0] if self.items else None

def _make_submission(pk):
    return SimpleNamespace(pk=pk, orga_urls=SimpleNamespace(reviews=f"/orga/sub/{pk}/reviews/"))

def _make_view(post_data, session=None, submission_pk=1):
    event = SimpleNamespace(slug="ev", orga_urls=SimpleNamespace(reviews="/orga/reviews/"))
    request = SimpleNamespace(
        POST=post_data,
        session={} if session is None else session,
        event=event,
        user=SimpleNamespace(pk=99),
    )
    return SimpleNamespace(request=request, submission=_make_submission(submission_pk))

def test_V2_088_BB_01_save_returns_current_submission_reviews(monkeypatch):
    view = _make_view({"review_submit": "save"}, session={})
    unreviewed_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", unreviewed_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/1/reviews/"
    assert view.request.session == {}
    unreviewed_mock.assert_not_called()

def test_V2_088_BB_02_save_and_next_finds_next_unreviewed(monkeypatch):
    view = _make_view({"review_submit": "save_and_next"}, session={})
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []

def test_V2_088_BB_03_skip_for_now_resets_ignore_keeping_current(monkeypatch):
    view = _make_view(
        {"review_submit": "skip_for_now"},
        session={"ev_ignored_reviews": [1, 2]},
        submission_pk=1,
    )
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]
    assert qs.exclude_calls == [[1, 2], [1]]

def test_V2_088_BB_04_missing_action_resets_ignore_to_empty(monkeypatch):
    view = _make_view({}, session={"ev_ignored_reviews": [2]}, submission_pk=1)
    qs = FakeQuerySet([_make_submission(2)])
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/sub/2/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []
    assert qs.exclude_calls == [[2], []]

def test_V2_088_BB_05_skip_for_now_same_ignore_set_no_retry_shows_message(monkeypatch):
    view = _make_view(
        {"review_submit": "skip_for_now"},
        session={"ev_ignored_reviews": [1]},
        submission_pk=1,
    )
    qs = FakeQuerySet([_make_submission(1)])
    msg_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)
    monkeypatch.setattr(review_module.messages, "success", msg_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/reviews/"
    assert view.request.session["ev_ignored_reviews"] == [1]
    assert qs.exclude_calls == [[1]]
    msg_mock.assert_called_once()

def test_V2_088_BB_06_no_unreviewed_submissions_left(monkeypatch):
    view = _make_view({"review_submit": "save_and_next"}, session={"ev_ignored_reviews": []})
    qs = FakeQuerySet([])
    msg_mock = MagicMock()
    monkeypatch.setattr(review_module, "unreviewed_submissions_for_user", lambda event, user: qs)
    monkeypatch.setattr(review_module.messages, "success", msg_mock)

    url = ReviewSubmission.get_success_url(view)

    assert url == "/orga/reviews/"
    assert view.request.session["ev_ignored_reviews"] == []
    assert qs.exclude_calls == [[]]
    msg_mock.assert_called_once()
```
