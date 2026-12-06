# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-249` (`Command.handle`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_249_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-249-WB-01 | `START → 1 → EXIT` | L22→thoát hàm (thoát vòng lặp) |
| P2 | V2-249-WB-02 | `START → 1 → 2 → 3 → 1 → EXIT ; START → 1 → 2 → 4 → 1 → EXIT` | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-249-WB-01 | P1 | `test_v2_249_c2_loop_zero_times` | cmd, out, err = _make_cmd(); called = []; sendtestemail.Command.handle(cmd, email=[]) | assert called == []; assert out == []; assert err == [] | L22→thoát hàm (thoát vòng lặp) | Pass |
| V2-249-WB-02 | P2 | `test_v2_249_c2_loop_success_and_exceptions` | cmd, out, err = _make_cmd(); sendtestemail.Command.handle(cmd, email=['ok@example.com', 'os@example.com', 'smtp@exampl… | assert out == ['OK:Test email sent to ok@example.com']; assert err == ['ERR:Failed to send test email to os@example.com: net err', 'ERR:Failed to send test email to … | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_249_Command_handle.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_249_Command_handle.py
# V2-249 (Command.handle) — Bộ test Hộp trắng (C2)
import smtplib
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import sendtestemail

pytestmark = pytest.mark.unit


def _make_cmd():
    out, err = [], []
    cmd = SimpleNamespace(
        stdout=SimpleNamespace(write=out.append),
        stderr=SimpleNamespace(write=err.append),
        style=SimpleNamespace(
            SUCCESS=lambda m: f"OK:{m}",
            ERROR=lambda m: f"ERR:{m}",
        ),
    )
    return cmd, out, err


def test_v2_249_c2_loop_zero_times(monkeypatch):
    """Phủ nhánh 2: L22→thoát hàm (vòng lặp 0 lần)."""
    cmd, out, err = _make_cmd()
    called = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: called.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=[])
    assert called == []
    assert out == []
    assert err == []


def test_v2_249_c2_loop_success_and_exceptions(monkeypatch):
    """Phủ nhánh 1 & 2: L22→L23 (lặp 3 lần: try thành công, except OSError, except SMTPException) rồi thoát."""
    cmd, out, err = _make_cmd()

    def fake_apply(**kw):
        addr = kw["kwargs"]["to"][0]
        if addr == "os@example.com":
            raise OSError("net err")
        if addr == "smtp@example.com":
            raise smtplib.SMTPException("smtp err")

    monkeypatch.setattr(sendtestemail.task_send_transient, "apply", fake_apply)
    sendtestemail.Command.handle(
        cmd, email=["ok@example.com", "os@example.com", "smtp@example.com"]
    )
    assert out == ["OK:Test email sent to ok@example.com"]
    assert err == [
        "ERR:Failed to send test email to os@example.com: net err",
        "ERR:Failed to send test email to smtp@example.com: smtp err",
    ]
```
