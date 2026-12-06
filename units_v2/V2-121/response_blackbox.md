# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-121` (`ReviewAssignment.get_form`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_121_ReviewAssignment_get_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.form_type | P1: 'submission' → ReviewerForProposalForm; P2: khác 'submission' (vd 'reviewer') → ProposalForReviewerForm | — |
| Self.request (HTMX) | P1: is_htmx(request) = False (không lọc submissions/reviewers); P2: is_htmx(request) = True (lọc theo POST.get('_field', '')) | — |
| Self.request.method | P1: 'POST' → truyền request.POST và request.FILES; P2: khác 'POST' (vd 'GET') → truyền None và None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-121-BB-01` | Phân hoạch | form_type: P1; HTMX: P1; method: P2 | is_htmx trả về False | form_type='submission', method='GET' | Khởi tạo ReviewerForProposalForm(None, files=None, event=..., prefix='submission', review_mapping=...) không có submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-02` | Phân hoạch | form_type: P2; HTMX: P1; method: P1 | is_htmx trả về False | form_type='reviewer', method='POST', POST={'a': '1'}, FILES={'f': 'x'} | Khởi tạo ProposalForReviewerForm(POST, files=FILES, event=..., prefix='reviewer', review_mapping=...) không có reviewers | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-03` | Phân hoạch | form_type: P1; HTMX: P2; method: P1 | is_htmx trả về True | form_type='submission', method='POST', POST={'_field': 'SUB1'} | Gọi event.submissions.filter(code='SUB1') và truyền submissions=... vào ReviewerForProposalForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-04` | Phân hoạch | form_type: P2; HTMX: P2; method: P1 | is_htmx trả về True | form_type='reviewer', method='POST', POST={'_field': 'REV1'} | Gọi event.reviewers.filter(code='REV1') và truyền reviewers=... vào ProposalForReviewerForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-05` | Phân hoạch | form_type: P1; HTMX: P2; method: P2 | is_htmx trả về True, POST={} (thiếu '_field') | form_type='submission', method='GET', POST={} | Gọi event.submissions.filter(code=''), truyền data=None, files=None, submissions=... | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_121_ReviewAssignment_get_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_121_ReviewAssignment_get_form.py
"""V2-121 (ReviewAssignment.get_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.form_type, self.request (HTMX), self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.views import review as review_views

from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit

def _make_view(form_type="submission", method="GET", post=None, files=None):
    sub_calls = []
    rev_calls = []
    event = SimpleNamespace(
        submissions=SimpleNamespace(
            filter=lambda **kw: (sub_calls.append(kw), f"SUB_QS:{kw['code']}")[1]
        ),
        reviewers=SimpleNamespace(
            filter=lambda **kw: (rev_calls.append(kw), f"REV_QS:{kw['code']}")[1]
        ),
    )
    request = SimpleNamespace(
        method=method,
        POST=post if post is not None else {},
        FILES=files if files is not None else {},
        event=event,
    )
    view = SimpleNamespace(
        form_type=form_type,
        request=request,
        review_mapping={"m": 1},
    )
    return view, sub_calls, rev_calls

@pytest.fixture
def stub_forms(monkeypatch):
    def make_form(tag):
        def _factory(*args, **kwargs):
            return {"form": tag, "args": args, "kwargs": kwargs}

        return _factory

    monkeypatch.setattr(
        review_views, "ReviewerForProposalForm", make_form("ReviewerForProposalForm")
    )
    monkeypatch.setattr(
        review_views, "ProposalForReviewerForm", make_form("ProposalForReviewerForm")
    )

def test_V2_121_BB_01(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view, sub_calls, rev_calls = _make_view(form_type="submission", method="GET")
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ReviewerForProposalForm"
    assert res["args"] == (None,)
    assert res["kwargs"] == {
        "files": None,
        "event": view.request.event,
        "prefix": "submission",
        "review_mapping": {"m": 1},
    }
    assert sub_calls == [] and rev_calls == []

def test_V2_121_BB_02(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view, sub_calls, rev_calls = _make_view(
        form_type="reviewer", method="POST", post={"a": "1"}, files={"f": "x"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ProposalForReviewerForm"
    assert res["args"] == ({"a": "1"},)
    assert res["kwargs"]["files"] == {"f": "x"}
    assert res["kwargs"]["prefix"] == "reviewer"
    assert "reviewers" not in res["kwargs"]
    assert sub_calls == [] and rev_calls == []

def test_V2_121_BB_03(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, rev_calls = _make_view(
        form_type="submission", method="POST", post={"_field": "SUB1"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ReviewerForProposalForm"
    assert sub_calls == [{"code": "SUB1"}]
    assert rev_calls == []
    assert res["kwargs"]["submissions"] == "SUB_QS:SUB1"

def test_V2_121_BB_04(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, rev_calls = _make_view(
        form_type="reviewer", method="POST", post={"_field": "REV1"}
    )
    res = ReviewAssignment.get_form(view)
    assert res["form"] == "ProposalForReviewerForm"
    assert rev_calls == [{"code": "REV1"}]
    assert sub_calls == []
    assert res["kwargs"]["reviewers"] == "REV_QS:REV1"

def test_V2_121_BB_05(monkeypatch, stub_forms):
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view, sub_calls, _ = _make_view(form_type="submission", method="GET", post={})
    res = ReviewAssignment.get_form(view)
    assert res["args"] == (None,)
    assert res["kwargs"]["files"] is None
    assert sub_calls == [{"code": ""}]
    assert res["kwargs"]["submissions"] == "SUB_QS:"
```
