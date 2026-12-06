# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-085` (`OutboxSend.single_send`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_085_OutboxSend_single_send.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-085-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 8 → EXIT` | L175→L178 (Sai); L179→L180 (Đúng); L180→L181 (lặp); L180→L182 (thoát vòng lặp) |
| P2 | V2-085-WB-02 | `START → 1 → 2 → EXIT` | — |
| P3 | V2-085-WB-03 | `START → 1 → 3 → 5 → 9 → 10 → EXIT` | L175→L178 (Sai); L179→L183 (Sai); L184→L185 (Đúng) |
| P4 | V2-085-WB-04 | `START → 1 → 3 → 5 → 9 → 11 → 12 → EXIT` | L175→L178 (Sai); L179→L183 (Sai); L184→L188 (Sai) |
| P5 | V2-085-WB-05 | `START → 1 → 3 → 4 → 12 → EXIT` | L175→L176 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-085-WB-01 | P1 | `test_V2_085_C2_branch_errors_loop` | view, request, err_msgs, _, sent = _setup(monkeypatch, mail=SimpleNamespace(state=QueuedM…; resp = OutboxSend.single_send(view, request) | assert resp.status_code == 302; assert err_msgs == ['E1', 'E2']; assert sent == [] | L175→L178 (Sai); L179→L180 (Đúng); L180→L181 (lặp); L180→L182 (thoát vòng lặp) | Pass |
| V2-085-WB-02 | P2 | `test_V2_085_C2_branch_does_not_exist` | view, request, err_msgs, _, sent = _setup(monkeypatch, missing=True); resp = OutboxSend.single_send(view, request) | assert resp.status_code == 302; assert len(err_msgs) == 1; assert sent == [] | — | Pass |
| V2-085-WB-03 | P3 | `test_V2_085_C2_branch_hx_request_true` | view, request, _, ok_msgs, sent = _setup(monkeypatch, mail=SimpleNamespace(state=QueuedMa…; resp = OutboxSend.single_send(view, request) | assert resp.status_code == 200; assert resp['HX-Trigger'] == 'updateSidebarCount'; assert len(sent) == 1 (+1 assert) | L175→L178 (Sai); L179→L183 (Sai); L184→L185 (Đúng) | Pass |
| V2-085-WB-04 | P4 | `test_V2_085_C2_branch_hx_request_false` | view, request, _, ok_msgs, sent = _setup(monkeypatch, mail=SimpleNamespace(state=QueuedMa…; resp = OutboxSend.single_send(view, request) | assert resp.status_code == 302; assert len(sent) == 1; assert len(ok_msgs) == 1 | L175→L178 (Sai); L179→L183 (Sai); L184→L188 (Sai) | Pass |
| V2-085-WB-05 | P5 | `test_V2_085_C2_branch_not_draft` | view, request, err_msgs, _, sent = _setup(monkeypatch, mail=SimpleNamespace(state=QueuedM…; resp = OutboxSend.single_send(view, request) | assert resp.status_code == 302; assert len(err_msgs) == 1; assert sent == [] | L175→L176 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_085_OutboxSend_single_send.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_085_OutboxSend_single_send.py
from types import SimpleNamespace

from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import OutboxSend


def _setup(monkeypatch, mail=None, missing=False, errors=(), headers=None):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append(m)
    )

    def fake_get(pk=None):
        if missing:
            raise QueuedMail.DoesNotExist()
        return mail

    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=fake_get),
        orga_urls=SimpleNamespace(outbox="/outbox/"),
    )
    request = SimpleNamespace(event=event, user="U", headers=headers or {})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent


def test_V2_085_C2_branch_does_not_exist(monkeypatch):
    # Nhánh except QueuedMail.DoesNotExist (L167→L174)
    view, request, err_msgs, _, sent = _setup(monkeypatch, missing=True)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(err_msgs) == 1
    assert sent == []


def test_V2_085_C2_branch_not_draft(monkeypatch):
    # Nhánh L175→L176 (Đúng)
    view, request, err_msgs, _, sent = _setup(
        monkeypatch, mail=SimpleNamespace(state=QueuedMailStates.SENT)
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(err_msgs) == 1
    assert sent == []


def test_V2_085_C2_branch_errors_loop(monkeypatch):
    # Nhánh L175→L178 (Sai), L179→L180 (Đúng), L180→L181 (lặp), L180→L182 (thoát vòng lặp)
    view, request, err_msgs, _, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=["E1", "E2"],
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["E1", "E2"]
    assert sent == []


def test_V2_085_C2_branch_hx_request_true(monkeypatch):
    # Nhánh L179→L183 (Sai), L184→L185 (Đúng)
    view, request, _, ok_msgs, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=[],
        headers={"HX-Request": "true"},
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 200
    assert resp["HX-Trigger"] == "updateSidebarCount"
    assert len(sent) == 1
    assert ok_msgs == []


def test_V2_085_C2_branch_hx_request_false(monkeypatch):
    # Nhánh L179→L183 (Sai), L184→L188 (Sai)
    view, request, _, ok_msgs, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=[],
        headers={},
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(sent) == 1
    assert len(ok_msgs) == 1
```
