# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-026` (`BulkTagging.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_026_BulkTagging_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp được chọn (khoá s-`<code>` = 'on') | Số lượng phần tử (bước nhảy 1) | 3 bài nộp | 0, 1, 2 bài nộp (không thể < 0) |
| Số bài nộp khớp mã trong sự kiện | Số lượng phần tử (bước nhảy 1) | 3 bài nộp | 0, 1, 2 bài nộp (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách nhãn (tags), Hành động (action), Đường dẫn chuyển hướng (next).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách nhãn (tags) | P1: có ít nhất 1 nhãn thuộc sự kiện | P2: rỗng hoặc thiếu nhãn → báo lỗi biểu mẫu |
| Hành động (action) | P1: 'add' (thêm nhãn); P2: 'remove' (gỡ nhãn) | P3: ngoài danh sách cho phép (vd 'toggle') → báo lỗi biểu mẫu |
| Số bài nộp được chọn (khoá s-`<code>` = 'on') | P1: có từ 1 bài nộp trở lên | P2: 0 bài nộp hoặc giá trị khác 'on' → cảnh báo chưa chọn bài |
| Số bài nộp khớp mã trong sự kiện | P1: có từ 1 bài nộp khớp trở lên | P2: 0 bài nộp khớp (mã không tồn tại) |
| Đường dẫn chuyển hướng (next) | P1: có đường dẫn hợp lệ → chuyển hướng; P2: không có → hiển thị lại trang | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-026-BB-01` | Phân hoạch | tag_form: F1; action: A1; khoá s-: K1; count: N1; next: X2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-02` | Phân hoạch | tag_form: F1; action: A2; khoá s-: K1; count: N1; next: X1 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A đã có T1 | POST /?next=/orga/event/e/submissions/ với tags=T1, action=remove, s-A=on (next đọc từ query string) | A không còn T1; message success 'Removed tags from 1 proposals.'; 302 redirect tới /orga/event/e/submissions/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-03` | Phân hoạch | tag_form: F2 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST action=add (không có tags), s-A=on | message error error_saving_changes; 200 render lại (self.get); A không đổi tag | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-04` | Phân hoạch | tag_form: F3 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=toggle, s-A=on | message error error_saving_changes; 200; không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-05` | Phân hoạch | khoá s-: K2 (value != 'on') | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=off | message warning 'No proposals were selected.'; A không có T1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-06` | Phân hoạch | count: N0 | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-NOPE=on | Không đổi DB; KHÔNG có message nào; 200 [NGHI LỖI: người dùng không được báo là 0 proposal được xử lý] | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-07` | Biên | số code chọn = 0 (min-1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add (không có s-) | message warning 'No proposals were selected.'; 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-08` | Cận biên | số code chọn = 1 (min) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission | POST tags=T1, action=add, s-A=on | A.tags chứa T1; message success 'Added tags to 1 proposals.'; 200 render (không có next) | Đúng như kết quả mong đợi | **Pass** |
| `V2-026-BB-09` | Cận biên | số code chọn = 2 (min+1) | event E có tag T1; submission A, B (SUBMITTED); user orga có quyền orga_update_submission; A và B đã có T1 | POST tags=T1, action=remove, s-A=on, s-B=on | A, B không còn T1; message success 'Removed tags from 2 proposals.' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_026_BulkTagging_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_026_BulkTagging_post.py
"""V2-026 (BulkTagging.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): khoá s-<code> với value=='on', số submission khớp code trong queryset (count)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): tag_form (tags, action), Input [self, request] → action, next url (get_next_url)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json
from types import SimpleNamespace

import pytest
from django.contrib.messages.storage.fallback import FallbackStorage
from django.db import transaction
from django.http import HttpResponse
from django.test import RequestFactory
from django.utils.crypto import get_random_string

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import BulkTagging
from pretalx.submission.models import SubmissionStates

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()


class _SimpleSession(dict):
    modified = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.session_key = get_random_string(32)


class _TagSet:
    def __init__(self, initial=()):
        self._tags = list(initial)

    def add(self, *tags):
        for tag in tags:
            if tag not in self._tags:
                self._tags.append(tag)

    def remove(self, *tags):
        self._tags = [t for t in self._tags if t not in tags]

    def __contains__(self, tag):
        return tag in self._tags


class _SubmissionQS:
    def __init__(self, subs):
        self._subs = list(subs)

    def filter(self, code__in=()):
        codes = set(code__in)
        return [s for s in self._subs if s.code in codes]


def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = _SimpleSession()
    request._messages = FallbackStorage(request)
    return request


def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


@pytest.fixture(autouse=True)
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)


@pytest.fixture
def event():
    return SimpleNamespace(pk=1, slug="demo")


@pytest.fixture
def orga():
    return SimpleNamespace(pk=10, is_authenticated=True)


ERR = str(phrases.base.error_saving_changes)


@pytest.fixture
def tagging():
    tag = SimpleNamespace(pk=1, tag="T1")
    a = SimpleNamespace(code="SUB1", state=SubmissionStates.SUBMITTED, tags=_TagSet())
    b = SimpleNamespace(code="SUB2", state=SubmissionStates.SUBMITTED, tags=_TagSet())
    return tag, a, b


def _tag_post(event, orga, tagging, data, path="/"):
    tag, a, b = tagging
    request = build_request(event, orga, method="post", data=data, path=path)
    view = BulkTagging()
    view.request = request
    has_tags = bool(data.get("tags"))
    action = data.get("action")
    if has_tags and action in ("add", "remove"):
        view.tag_form = SimpleNamespace(
            is_valid=lambda: True,
            cleaned_data={"tags": [tag], "action": action},
        )
    else:
        view.tag_form = SimpleNamespace(is_valid=lambda: False)
    view.submissions = _SubmissionQS([a, b])
    view.get = lambda req, *args, **kwargs: HttpResponse(status=200)
    return request, view.post(request)


def _has(sub, tag):
    return tag in sub.tags


@pytest.mark.parametrize("tc", ["V2-026-BB-01"], ids=["V2-026-BB-01"])
def test_tag_add_one(event, orga, tagging, tc):
    tag, a, _ = tagging
    request, resp = _tag_post(event, orga, tagging, {"tags": tag.pk, "action": "add", f"s-{a.code}": "on"})
    assert _has(a, tag) and msgs(request) == [("success", "Added tags to 1 proposals.")]
    assert resp.status_code == 200


def test_V2_026_BB_02(event, orga, tagging):
    tag, a, _ = tagging
    a.tags.add(tag)
    nxt = f"/orga/event/{event.slug}/submissions/"
    data = {"tags": tag.pk, "action": "remove", f"s-{a.code}": "on"}
    request, resp = _tag_post(event, orga, tagging, data, path=f"/?next={nxt}")
    assert not _has(a, tag) and msgs(request) == [("success", "Removed tags from 1 proposals.")]
    assert resp.status_code == 302 and resp.url == nxt


@pytest.mark.parametrize(
    "data_fn",
    [lambda t: {"action": "add"}, lambda t: {"tags": t.pk, "action": "toggle"}],
    ids=["V2-026-BB-03", "V2-026-BB-04"],
)
def test_tag_invalid_form(event, orga, tagging, data_fn):
    tag, a, _ = tagging
    request, resp = _tag_post(event, orga, tagging, {**data_fn(tag), f"s-{a.code}": "on"})
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200 and not _has(a, tag)


@pytest.mark.parametrize("select", ["off"], ids=["V2-026-BB-05"])
def test_tag_none_selected(event, orga, tagging, select):
    tag, a, _ = tagging
    data = {"tags": tag.pk, "action": "add", **({f"s-{a.code}": select} if select else {})}
    request, resp = _tag_post(event, orga, tagging, data)
    assert msgs(request) == [("warning", "No proposals were selected.")] and resp.status_code == 200
    assert not _has(a, tag)


def test_V2_026_BB_06(event, orga, tagging):
    tag, a, b = tagging
    request, resp = _tag_post(event, orga, tagging, {"tags": tag.pk, "action": "add", "s-NOPE": "on"})
    assert msgs(request) == [] and resp.status_code == 200
    assert not _has(a, tag) and not _has(b, tag)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize("select", [None], ids=["V2-026-BB-07"])
def test_tag_none_selected_bva(event, orga, tagging, select):
    tag, a, _ = tagging
    data = {"tags": tag.pk, "action": "add", **({f"s-{a.code}": select} if select else {})}
    request, resp = _tag_post(event, orga, tagging, data)
    assert msgs(request) == [("warning", "No proposals were selected.")] and resp.status_code == 200
    assert not _has(a, tag)


@pytest.mark.parametrize("tc", ["V2-026-BB-08"], ids=["V2-026-BB-08"])
def test_tag_add_one_bva(event, orga, tagging, tc):
    tag, a, _ = tagging
    request, resp = _tag_post(event, orga, tagging, {"tags": tag.pk, "action": "add", f"s-{a.code}": "on"})
    assert _has(a, tag) and msgs(request) == [("success", "Added tags to 1 proposals.")]
    assert resp.status_code == 200


def test_V2_026_BB_09(event, orga, tagging):
    tag, a, b = tagging
    a.tags.add(tag)
    b.tags.add(tag)
    request, _ = _tag_post(
        event, orga, tagging, {"tags": tag.pk, "action": "remove", f"s-{a.code}": "on", f"s-{b.code}": "on"}
    )
    assert not _has(a, tag) and not _has(b, tag)
    assert msgs(request) == [("success", "Removed tags from 2 proposals.")]
```
