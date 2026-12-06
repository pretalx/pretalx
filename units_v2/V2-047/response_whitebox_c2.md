# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-047` (`EventAuth.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/auth.py` (dòng 145–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_047_EventAuth_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **8 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-047-WB-01 | `START → 1 → 3 → 5 → 7 → 14 → EXIT` | L168→L171 (Sai); L173→L181 (Sai) |
| P2 | V2-047-WB-02 | `START → 1 → 2 → EXIT` | — |
| P3 | V2-047-WB-03 | `START → 1 → 3 → 4 → EXIT` | — |
| P4 | V2-047-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L168→L169 (Đúng) |
| P5 | V2-047-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 14 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L176 (khớp) |
| P6 | V2-047-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 14 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L178 (khớp) |
| P7 | V2-047-WB-07 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 12 → 13 → 14 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L180 (khớp) |
| P8 | V2-047-WB-08 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 12 → 14 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L181 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-047-WB-01 | P1 | `test_c2_no_target_redirects_base` | _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {'child_session_…; req = _make_request({'session': 's1'}); resp = EventAuth.post(req) | assert resp.url == '/base/'; assert req.session['pretalx_event_access_1'] == 'p1' | L168→L171 (Sai); L173→L181 (Sai) | Pass |
| V2-047-WB-02 | P2 | `test_c2_store_load_except` | _patch_store(monkeypatch, {'s1': SuspiciousOperation('corrupt')}); EventAuth.post(_make_request({'session': 's1'})) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | — | Pass |
| V2-047-WB-03 | P3 | `test_c2_parent_load_except` | _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': KeyError('bad')}); EventAuth.post(_make_request({'session': 's1'})) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | — | Pass |
| V2-047-WB-04 | P4 | `test_c2_missing_child_session_raises` | _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {}}); EventAuth.post(_make_request({'session': 's1'})) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | L168→L169 (Đúng) | Pass |
| V2-047-WB-05 | P5 | `test_c2_target_match_cases[cfp-/cfp/]` | Tham số (target, expected_url) = ('cfp', '/cfp/'); _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {'child_session_…; resp = EventAuth.post(_make_request({'session': 's1', 'target': target})) | assert resp.url == expected_url | L168→L171 (Sai); L173→L174 (Đúng); L175→L176 (khớp) | Pass |
| V2-047-WB-06 | P6 | `test_c2_target_match_cases[schedule-/sched/]` | Tham số (target, expected_url) = ('schedule', '/sched/'); _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {'child_session_…; resp = EventAuth.post(_make_request({'session': 's1', 'target': targe… | assert resp.url == expected_url | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L178 (khớp) | Pass |
| V2-047-WB-07 | P7 | `test_c2_target_match_cases[wip_schedule-/wip/]` | Tham số (target, expected_url) = ('wip_schedule', '/wip/'); _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {'child_session_…; resp = EventAuth.post(_make_request({'session': 's1', 'target': tar… | assert resp.url == expected_url | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L180 (khớp) | Pass |
| V2-047-WB-08 | P8 | `test_c2_target_match_cases[unknown-/base/]` | Tham số (target, expected_url) = ('unknown', '/base/'); _patch_store(monkeypatch, {'s1': {'pretalx_event_access_1': 'p1'}, 'p1': {'child_session_…; resp = EventAuth.post(_make_request({'session': 's1', 'target': target}… | assert resp.url == expected_url | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L181 (không khớp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_047_EventAuth_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_047_EventAuth_post.py
# V2-047 (EventAuth.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import PermissionDenied, SuspiciousOperation
from pretalx.cfp.views import auth as auth_module
from pretalx.cfp.views.auth import EventAuth

pytestmark = pytest.mark.unit


def _make_request(post_data, event_pk=1):
    event = SimpleNamespace(
        pk=event_pk,
        urls=SimpleNamespace(base="/base/", schedule="/sched/"),
        cfp=SimpleNamespace(urls=SimpleNamespace(public="/cfp/")),
        wip_schedule=SimpleNamespace(urls=SimpleNamespace(public="/wip/")),
    )
    return SimpleNamespace(POST=post_data, event=event, session={})


def _patch_store(monkeypatch, mapping):
    class _Store:
        def __init__(self, key):
            self.key = key

        def load(self):
            val = mapping[self.key]
            if isinstance(val, Exception):
                raise val
            return val

    monkeypatch.setattr(auth_module, "SessionStore", _Store)


def test_c2_store_load_except(monkeypatch):
    _patch_store(monkeypatch, {"s1": SuspiciousOperation("corrupt")})
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_parent_load_except(monkeypatch):
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": KeyError("bad")},
    )
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_missing_child_session_raises(monkeypatch):
    # L168->L169 (True)
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {}},
    )
    with pytest.raises(PermissionDenied):
        EventAuth.post(_make_request({"session": "s1"}))


def test_c2_no_target_redirects_base(monkeypatch):
    # L168->L171 (False), L173->L181 (False)
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {"child_session_1": True}},
    )
    req = _make_request({"session": "s1"})
    resp = EventAuth.post(req)
    assert resp.url == "/base/"
    assert req.session["pretalx_event_access_1"] == "p1"


@pytest.mark.parametrize(
    ("target", "expected_url"),
    [
        ("cfp", "/cfp/"),              # L173->L174 (T), L175->L176 (match)
        ("schedule", "/sched/"),       # L175->L177 (no), L177->L178 (match)
        ("wip_schedule", "/wip/"),     # L177->L179 (no), L179->L180 (match)
        ("unknown", "/base/"),         # L179->L181 (no)
    ],
)
def test_c2_target_match_cases(monkeypatch, target, expected_url):
    _patch_store(
        monkeypatch,
        {"s1": {"pretalx_event_access_1": "p1"}, "p1": {"child_session_1": True}},
    )
    resp = EventAuth.post(_make_request({"session": "s1", "target": target}))
    assert resp.url == expected_url
```
