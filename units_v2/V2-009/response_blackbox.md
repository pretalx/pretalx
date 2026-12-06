# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-009` (`Command.handle`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/management/commands/shell.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_009_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_non_interactive(options) | P1: False (TTY); P2: True (có --command / stdin pipe) → verbosity=0 | — |
| Print_sql | P1: False; P2: True → bật debug cursor | — |
| Unsafe_disable_scopes | P1: False; P2: True → chạy không scope | — |
| Event (slug) | P1: slug tồn tại (không phân biệt hoa thường, có khoảng trắng bao quanh) | P2: None/'' → lỗi; P3: không tồn tại → 'Event not found!' |
| No_startup / PYTHONSTARTUP | P1: không có → tạo file startup tạm; P2: có → chạy thẳng trong scope | — |
| Interface / IPython | P1: 'python'/'bpython' → kiểu '>>>'; P2: khác + có IPython → 'In [0]'; P3: khác + không có IPython → '>>>' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-009-BB-01` | Phân hoạch | is_non_interactive(options): P1; print_sql: P1; unsafe_disable_scopes: P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P1 | môi trường TTY, không --command; Event slug 'demo'; PYTHONSTARTUP chưa đặt; mock BaseShell.handle | call_command('shell', event='  DEMO ', interface='python') | Tìm được event 'demo' (self.scoped_event); trong lúc super().handle chạy: PYTHONSTARTUP trỏ file .py chứa "event = Event.objects.get(slug='demo')"; stdout '>>> event' và repr(event); sau khi xong PYTHONSTARTUP bị xoá và file tạm bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-02` | Phân hoạch | is_non_interactive(options): P2; print_sql: P2; unsafe_disable_scopes: P2 | logger 'django.db.backends' không có handler; mock BaseShell.handle | call_command('shell', print_sql=True, unsafe_disable_scopes=True, command='1') | options['verbosity']==0; connection.force_debug_cursor=True; logger level DEBUG + 1 StreamHandler; super().handle gọi trong scopes_disabled(), không cần event | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-03` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P2 | môi trường TTY; Event 'demo'; mock BaseShell.handle | call_command('shell', event='demo', no_startup=True) | super().handle gọi trong scope(event); không ghi PYTHONSTARTUP, không tạo file tạm | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-04` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P2 | TTY; IPython cài sẵn; Event 'demo' | call_command('shell', event='demo') | stdout chứa 'In [0]: event' và 'Out[0]: <repr event>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-05` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P3 | TTY; mock import IPython ném ImportError; Event 'demo' | call_command('shell', event='demo') | stdout chứa '>>> event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-06` | Phân hoạch | event (slug): P2 (None) | TTY; không truyền event, unsafe_disable_scopes=False | call_command('shell') | stdout 'Call this command with an --event or disable scoping with --unsafe-disable-scopes!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-07` | Phân hoạch | event (slug): P2 ('') | TTY | call_command('shell', event='') | Như trên: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-08` | Phân hoạch | event (slug): P3 | không có event 'nope' | call_command('shell', event='nope') | stdout 'Event not found!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_009_Command_handle.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_009_Command_handle.py
"""V2-009 (Command.handle) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_non_interactive(options), print_sql, unsafe_disable_scopes, Input [self] → event (slug), no_startup / PYTHONSTARTUP, Input [self] → interface / IPython
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import logging
import os
import sys
from io import StringIO
from pathlib import Path
from types import SimpleNamespace

import pytest
from django.core.management import call_command
from django.core.management.commands import shell as base_shell

from pretalx.common.management.commands import shell as shell_mod
from pretalx.common.management.commands.shell import Command


def _stub_event_lookup(monkeypatch, event=None, *, expected_slug=None):
    def _filter(**kwargs):
        slug = kwargs.get("slug__iexact", "")
        matched = event if (event is not None and (expected_slug is None or slug.lower() == expected_slug)) else None
        return SimpleNamespace(first=lambda: matched)

    monkeypatch.setattr(shell_mod.Event, "objects", SimpleNamespace(filter=_filter))


def test_V2_009_BB_01(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = SimpleNamespace(slug="demo")
    _stub_event_lookup(monkeypatch, event, expected_slug="demo")
    captured = {}

    def _fake_handle(self, *args, **options):
        captured["startup"] = os.environ.get("PYTHONSTARTUP")
        captured["content"] = Path(captured["startup"]).read_text()

    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    out = StringIO()
    call_command("shell", event="  DEMO ", interface="python", stdout=out)
    assert "event = Event.objects.get(slug='demo')" in captured["content"]
    assert ">>> event" in out.getvalue()
    assert repr(event) in out.getvalue()
    assert "PYTHONSTARTUP" not in os.environ
    assert not Path(captured["startup"]).exists()


def test_V2_009_BB_02(monkeypatch, mocker):
    logger = logging.getLogger("django.db.backends")
    orig_handlers = list(logger.handlers)
    orig_level = logger.level
    logger.handlers.clear()
    captured = {}
    fake_conn = SimpleNamespace(force_debug_cursor=False)
    monkeypatch.setattr(shell_mod, "connection", fake_conn)

    def _fake_handle(self, *args, **options):
        captured["verbosity"] = options["verbosity"]

    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    try:
        call_command("shell", print_sql=True, unsafe_disable_scopes=True, command="1")
        assert captured["verbosity"] == 0
        assert fake_conn.force_debug_cursor is True
        assert logger.level == logging.DEBUG
        assert len(logger.handlers) == 1
    finally:
        logger.handlers = orig_handlers
        logger.setLevel(orig_level)


def test_V2_009_BB_03(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = SimpleNamespace(slug="demo")
    _stub_event_lookup(monkeypatch, event, expected_slug="demo")
    captured = {}

    def _fake_handle(self, *args, **options):
        captured["startup"] = os.environ.get("PYTHONSTARTUP")

    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    call_command("shell", event="demo", no_startup=True)
    assert captured["startup"] is None


def test_V2_009_BB_04(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = SimpleNamespace(slug="demo")
    _stub_event_lookup(monkeypatch, event, expected_slug="demo")
    mocker.patch.dict(sys.modules, {"IPython": SimpleNamespace()})
    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", return_value=None)
    out = StringIO()
    call_command("shell", event="demo", stdout=out)
    assert "In [0]: event" in out.getvalue()
    assert f"Out[0]: {repr(event)}" in out.getvalue()


def test_V2_009_BB_05(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = SimpleNamespace(slug="demo")
    _stub_event_lookup(monkeypatch, event, expected_slug="demo")
    mocker.patch.dict(sys.modules, {"IPython": None})
    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", return_value=None)
    out = StringIO()
    call_command("shell", event="demo", stdout=out)
    assert ">>> event" in out.getvalue()


@pytest.mark.parametrize(
    "kwargs, expected_msg",
    [
        ({}, "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"),
        ({"event": ""}, "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"),
        ({"event": "nope"}, "Event not found!"),
    ],
    ids=["V2-009-BB-06", "V2-009-BB-07", "V2-009-BB-08"],
)
def test_shell_error_exits(monkeypatch, kwargs, expected_msg):
    _stub_event_lookup(monkeypatch, None)
    out = StringIO()
    with pytest.raises(SystemExit) as exc:
        call_command("shell", stdout=out, **kwargs)
    assert exc.value.code == -1
    assert expected_msg in out.getvalue()
```
