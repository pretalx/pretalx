# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-179` (`MailDelete.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_179_MailDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-179-WB-01 | `START → 1 → 2 → EXIT` | L253→L254 (Đúng) |
| P2 | V2-179-WB-02 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) |
| P3 | V2-179-WB-03 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-179-WB-01 | P1 | `test_V2_179_C2_01_empty_mails_true_branch` | view, request, _, err_mock, suc_mock = _setup(monkeypatch, 0); resp = MailDelete.post(view, request) | assert resp.status_code == 302; assert resp.url == '/orga/outbox/'; err_mock.assert_called_once() (+1 assert) | L253→L254 (Đúng) | Pass |
| V2-179-WB-02 | P2 | `test_V2_179_C2_02_one_mail_loop_enter_and_exit` | view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 1); resp = MailDelete.post(view, request) | assert resp.status_code == 302; assert resp.url == '/orga/outbox/'; mail_list[0].log_action.assert_called_once_with('pretalx.mail.delete', person=request.user, orga=True) (+3 assert) | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) | Pass |
| V2-179-WB-03 | P3 | `test_V2_179_C2_03_two_mails_loop_multiple_iterations` | view, request, mail_list, _, suc_mock = _setup(monkeypatch, 2); resp = MailDelete.post(view, request) | assert resp.status_code == 302; suc_mock.assert_called_once_with(request, '2 emails have been discarded.') | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_179_MailDelete_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_179_MailDelete_post.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import mails as mails_view
from pretalx.orga.views.mails import MailDelete


def _setup(monkeypatch, count):
    err_mock = MagicMock()
    suc_mock = MagicMock()
    monkeypatch.setattr(mails_view.messages, "error", err_mock)
    monkeypatch.setattr(mails_view.messages, "success", suc_mock)
    mail_list = [SimpleNamespace(log_action=MagicMock(), delete=MagicMock()) for _ in range(count)]
    request = SimpleNamespace(user=SimpleNamespace(pk=7))
    view = SimpleNamespace(queryset=mail_list, action_back_url="/orga/outbox/", request=request)
    return view, request, mail_list, err_mock, suc_mock


def test_V2_179_C2_01_empty_mails_true_branch(monkeypatch):
    """Phủ nhánh L253→L254 (True): mails rỗng báo lỗi và redirect."""
    view, request, _, err_mock, suc_mock = _setup(monkeypatch, 0)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    err_mock.assert_called_once()
    suc_mock.assert_not_called()


def test_V2_179_C2_02_one_mail_loop_enter_and_exit(monkeypatch):
    """Phủ nhánh L253→L261 (False), L261→L262 (lặp 1 lần), L261→L265 (thoát vòng lặp)."""
    view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 1)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    assert resp.url == "/orga/outbox/"
    mail_list[0].log_action.assert_called_once_with(
        "pretalx.mail.delete", person=request.user, orga=True
    )
    mail_list[0].delete.assert_called_once()
    err_mock.assert_not_called()
    suc_mock.assert_called_once_with(request, "The email has been discarded.")


def test_V2_179_C2_03_two_mails_loop_multiple_iterations(monkeypatch):
    """Phủ vòng lặp 2 lần (L261→L262→L261→L262→L265)."""
    view, request, mail_list, _, suc_mock = _setup(monkeypatch, 2)

    resp = MailDelete.post(view, request)

    assert resp.status_code == 302
    for m in mail_list:
        m.log_action.assert_called_once_with("pretalx.mail.delete", person=request.user, orga=True)
        m.delete.assert_called_once()
    suc_mock.assert_called_once_with(request, "2 emails have been discarded.")
```
