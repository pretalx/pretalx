# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-170` (`send_outbox_mails`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_170_send_outbox_mails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-170-WB-01 | `START → 1 → 2 → 3 → 5 → 2 → 7 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) |
| P2 | V2-170-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 7 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) |
| P3 | V2-170-WB-03 | `START → 1 → 2 → 7 → EXIT` | L186→L194 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-170-WB-01 | P1 | `test_c2_loop_without_progress` | sent = []; ev = _make_event([SimpleNamespace(pk=1)]) | assert queue_domain.send_outbox_mails(event=ev, mail_pks=[1], progress=None) == {'count': 1}; assert sent == [1] | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) | Pass |
| V2-170-WB-02 | P2 | `test_c2_loop_with_progress_and_exception` | logged = []; prog = []; ev = _make_event([SimpleNamespace(pk=1), SimpleNamespace(pk=2)]) (+1 thiết lập) | assert res == {'count': 2}; assert logged == [('Failed to send mail %d', 1)]; assert prog == [(1, 2), (2, 2)] | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) | Pass |
| V2-170-WB-03 | P3 | `test_c2_loop_zero_times` | Gọi `test_c2_loop_zero_times` | assert queue_domain.send_outbox_mails(event=_make_event([]), mail_pks=[]) == {'count': 0} | L186→L194 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_170_send_outbox_mails.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_170_send_outbox_mails.py
# V2-170 (send_outbox_mails) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import queue as queue_domain

pytestmark = pytest.mark.unit


def _make_event(mails):
    return SimpleNamespace(
        queued_mails=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(select_related=lambda *a: list(mails))
        )
    )


def test_c2_loop_zero_times(monkeypatch):
    # Phủ nhánh 2: L186->L194 (thoát vòng lặp ngay, 0 lần)
    monkeypatch.setattr(queue_domain, "send_draft", lambda *a, **kw: None)
    assert queue_domain.send_outbox_mails(event=_make_event([]), mail_pks=[]) == {"count": 0}


def test_c2_loop_without_progress(monkeypatch):
    # Phủ nhánh 1: L186->L187 (lặp) và nhánh 3: L191->L186 (progress Sai)
    sent = []
    monkeypatch.setattr(queue_domain, "send_draft", lambda m, requestor=None: sent.append(m.pk))
    ev = _make_event([SimpleNamespace(pk=1)])
    assert queue_domain.send_outbox_mails(event=ev, mail_pks=[1], progress=None) == {"count": 1}
    assert sent == [1]


def test_c2_loop_with_progress_and_exception(monkeypatch):
    # Phủ nhánh 1: L186->L187 (lặp 2 lần), nhánh except L189-190, và nhánh 4: L191->L192 (progress Đúng)
    logged = []
    prog = []

    def fake_send(m, requestor=None):
        if m.pk == 1:
            raise ValueError("fail")

    monkeypatch.setattr(queue_domain, "send_draft", fake_send)
    monkeypatch.setattr(queue_domain.logger, "exception", lambda msg, pk: logged.append((msg, pk)))
    ev = _make_event([SimpleNamespace(pk=1), SimpleNamespace(pk=2)])
    res = queue_domain.send_outbox_mails(
        event=ev, mail_pks=[1, 2], progress=lambda c, t: prog.append((c, t))
    )
    assert res == {"count": 2}
    assert logged == [("Failed to send mail %d", 1)]
    assert prog == [(1, 2), (2, 2)]
```
