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
