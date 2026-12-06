# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-037` (`BulkReview.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_037_BulkReview_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| POST['_submission'] | C1: code thuộc self.submissions (reviewable cho user) | C2: thiếu/rỗng; C3: code không tồn tại/không reviewable |
| Header HX-Request | H1: có (htmx); H2: không có | — |
| ReviewForm.is_valid() | V1: hợp lệ | V2: không hợp lệ (vd score ngoài choices) |
| Form.has_changed() | D1: True; D2: False | — |
| Review cũ của user cho submission | R1: chưa có; R2: đã có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-037-BB-01` | Phân hoạch | POST['_submission']: C1; HX-Request: H2; is_valid: V1; has_changed: D1; review cũ: R1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=2, ABC-text='ok' | Tạo Review(user=U, submission=ABC) với score 2; message success saved; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-02` | Phân hoạch | POST['_submission']: C1; HX-Request: H1; is_valid: V1; has_changed: D2; review cũ: R2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3); U đã có review ABC score 1, text 'ok' | POST _submission='ABC', ABC-score_<C1>=1, ABC-text='ok' (giống hệt review cũ), header HX-Request: true | form.save() KHÔNG được gọi (review không đổi, số Review U-ABC vẫn 1); 200 render 'orga/review/bulk.html#bulk-review-row' với row.state='saved', row.submission=ABC | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-03` | Phân hoạch | POST['_submission']: C2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST {} (không htmx) | message error error_saving_changes; 302 redirect tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-04` | Phân hoạch | POST['_submission']: C3; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='NOPE', header HX-Request: true | HttpResponse 404 (body rỗng); không có message | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-05` | Phân hoạch | is_valid: V2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=99 | Không lưu; message error error_saving_changes; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-06` | Phân hoạch | is_valid: V2; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', score=99, HX-Request | 200 partial bulk-review-row với row.state='error', form.errors có field score; không lưu | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_037_BulkReview_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_037_BulkReview_post.py
"""V2-037 (BulkReview.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST['_submission'], header HX-Request, ReviewForm.is_valid(), Input [self, request] → form.has_changed(), review cũ của user cho submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.contrib.messages.storage.fallback import FallbackStorage
from django.db import transaction
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import BulkReview

V = "pretalx.orga.views.review."
ERR = str(phrases.base.error_saving_changes)
_rf = RequestFactory()


@pytest.fixture(autouse=True)
def _noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)


def _build_request(event, user, data=None, headers=None, path="/bulk/"):
    kw = {f"HTTP_{k.upper().replace('-', '_')}": v for k, v in (headers or {}).items()}
    request = _rf.post(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = {}
    request._messages = FallbackStorage(request)
    return request


def _msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


def _make_bulk_view(
    *,
    submission_code="ABC",
    submission_exists=True,
    existing_review=None,
    form=None,
    data=None,
    headers=None,
):
    submission = SimpleNamespace(code=submission_code, pk=1) if submission_exists else None
    user = SimpleNamespace(pk=7)
    event = SimpleNamespace(
        reviews=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *args: SimpleNamespace(first=lambda: existing_review)
            )
        )
    )
    request = _build_request(event, user, data=data, headers=headers)
    view = BulkReview()
    view.request = request
    view.categories = []
    view.can_view_speakers = True
    view.submissions = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(
            first=lambda: submission if kw.get("code") == submission_code else None
        )
    )
    if form is not None:
        view._build_form = MagicMock(return_value=form)
    return request, view, submission


def test_V2_037_BB_01():
    cat_id = 10
    score_id = "2"
    saved_reviews = []
    form = MagicMock()
    form.is_valid.return_value = True
    form.has_changed.return_value = True
    form.save.side_effect = lambda: saved_reviews.append({"score": 2})

    data = {"_submission": "ABC", f"ABC-score_{cat_id}": score_id, "ABC-text": "ok"}
    request, view, abc = _make_bulk_view(submission_code="ABC", form=form, data=data)

    resp = view.post(request)

    view._build_form.assert_called_once_with(abc, instance=None, bind_data=True)
    assert form.save.called and saved_reviews == [{"score": 2}]
    assert _msgs(request) == [("success", str(phrases.base.saved))]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_02(mocker):
    cat_id = 10
    score_id = "1"
    existing_review = SimpleNamespace(pk=5, text="ok")
    form = MagicMock()
    form.is_valid.return_value = True
    form.has_changed.return_value = False

    render = mocker.patch(V + "render", return_value=HttpResponse())
    data = {"_submission": "ABC", f"ABC-score_{cat_id}": score_id, "ABC-text": "ok"}
    request, view, abc = _make_bulk_view(
        submission_code="ABC",
        existing_review=existing_review,
        form=form,
        data=data,
        headers={"HX-Request": "true"},
    )

    resp = view.post(request)

    view._build_form.assert_called_once_with(abc, instance=existing_review, bind_data=True)
    assert not form.save.called
    template, ctx = render.call_args.args[1], render.call_args.args[2]
    assert template == "orga/review/bulk.html#bulk-review-row"
    assert ctx["row"]["state"] == "saved" and ctx["row"]["submission"] == abc
    assert resp.status_code == 200


def test_V2_037_BB_03():
    request, view, _ = _make_bulk_view(submission_code="ABC", data={})
    resp = view.post(request)
    assert _msgs(request) == [("error", ERR)]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_04():
    request, view, _ = _make_bulk_view(
        submission_code="ABC",
        data={"_submission": "NOPE"},
        headers={"HX-Request": "true"},
    )
    resp = view.post(request)
    assert resp.status_code == 404 and resp.content == b"" and _msgs(request) == []


def test_V2_037_BB_05():
    cat_id = 10
    form = MagicMock()
    form.is_valid.return_value = False
    form.errors = {f"score_{cat_id}": ["Invalid choice."]}

    data = {"_submission": "ABC", f"ABC-score_{cat_id}": "99"}
    request, view, _ = _make_bulk_view(submission_code="ABC", form=form, data=data)

    resp = view.post(request)

    assert not form.save.called
    assert _msgs(request) == [("error", ERR)]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_06(mocker):
    cat_id = 10
    form = MagicMock()
    form.is_valid.return_value = False
    form.errors = {f"score_{cat_id}": ["Invalid choice."]}

    render = mocker.patch(V + "render", return_value=HttpResponse())
    data = {"_submission": "ABC", f"ABC-score_{cat_id}": "99"}
    request, view, _ = _make_bulk_view(
        submission_code="ABC",
        form=form,
        data=data,
        headers={"HX-Request": "true"},
    )

    resp = view.post(request)

    row = render.call_args.args[2]["row"]
    assert resp.status_code == 200
    assert render.call_args.args[1] == "orga/review/bulk.html#bulk-review-row"
    assert row["state"] == "error" and f"score_{cat_id}" in row["form"].errors
    assert not form.save.called
```
