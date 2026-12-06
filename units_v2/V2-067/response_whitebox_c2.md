# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-067` (`task_export_schedule_html`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/tasks.py` (dòng 18–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_067_task_export_schedule_html.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-067-WB-01 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P2 | V2-067-WB-02 | `START → 1 → 3 → 4 → EXIT` | L27→L31 (Sai); L32→L33 (Đúng) |
| P3 | V2-067-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) |
| P4 | V2-067-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) |
| P5 | V2-067-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) |
| P6 | V2-067-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-067-WB-01 | P1 | `test_c2_event_not_found` | _, logger_mock = _patch_deps(monkeypatch, event=None) | assert task_export_schedule_html(event_id=1) is None; logger_mock.error.assert_called_once() | L27→L28 (Đúng) | Pass |
| V2-067-WB-02 | P2 | `test_c2_event_no_schedule` | event = SimpleNamespace(slug='demo', current_schedule=None); _, logger_mock = _patch_deps(monkeypatch, event=event) | assert task_export_schedule_html(event_id=1) is None; logger_mock.error.assert_called_once() | L27→L31 (Sai); L32→L33 (Đúng) | Pass |
| V2-067-WB-03 | P3 | `test_c2_cached_file_missing` | event = SimpleNamespace(slug='demo', current_schedule=object()); _, logger_mock = _patch_deps(monkeypatch, event=event, cached_file=None) | assert task_export_schedule_html(event_id=1, cached_file_id='missing') is None; logger_mock.error.assert_called_once() | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) | Pass |
| V2-067-WB-04 | P4 | `test_c2_no_cached_file_exports_and_returns_none` | event = SimpleNamespace(slug='demo', current_schedule=object()); export_mock, _ = _patch_deps(monkeypatch, event=event, cached_file=None) | assert task_export_schedule_html(event_id=1, cached_file_id=None) is None; export_mock.assert_called_once_with(event, as_zip=True) | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) | Pass |
| V2-067-WB-05 | P5 | `test_c2_cached_file_success` | event = SimpleNamespace(slug='demo', current_schedule=object()); zip_path = tmp_path / 'ok.zip'; zip_path.write_bytes(b'zipbytes') (+2 thiết lập) | assert task_export_schedule_html(event_id=1, cached_file_id='cf-ok') == 'cf-ok'; cached_file.file.save.assert_called_once(); assert not zip_path.exists() | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) | Pass |
| V2-067-WB-06 | P6 | `test_c2_cached_file_zip_not_found` | event = SimpleNamespace(slug='demo', current_schedule=object()); cached_file = SimpleNamespace(filename='missing.zip', file=SimpleNamespace(save=MagicMock…; _, logger_mock = _patch_deps(monkeypatch, event=event, cached_… | assert task_export_schedule_html(event_id=1, cached_file_id='cf-miss') is None; logger_mock.exception.assert_called_once() | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_067_task_export_schedule_html.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_067_task_export_schedule_html.py
# V2-067 (task_export_schedule_html) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.agenda import html_export as html_export_mod
from pretalx.agenda import tasks as tasks_mod
from pretalx.agenda.tasks import task_export_schedule_html
from pretalx.common.models.file import CachedFile
from pretalx.event.models import Event

pytestmark = pytest.mark.unit


def _patch_deps(monkeypatch, *, event=None, cached_file=None, zip_path=None):
    monkeypatch.setattr(tasks_mod, "scopes_disabled", lambda: nullcontext())
    monkeypatch.setattr(tasks_mod, "scope", lambda **kw: nullcontext())
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(
            prefetch_related=lambda *a, **kw: SimpleNamespace(
                filter=lambda **fkw: SimpleNamespace(first=lambda: event)
            )
        ),
    )
    monkeypatch.setattr(
        CachedFile,
        "objects",
        SimpleNamespace(
            filter=lambda **fkw: SimpleNamespace(first=lambda: cached_file)
        ),
    )
    export_mock = MagicMock()
    monkeypatch.setattr(html_export_mod, "export_event_html", export_mock)
    monkeypatch.setattr(html_export_mod, "get_export_zip_path", lambda ev: zip_path)
    logger_mock = MagicMock()
    monkeypatch.setattr(tasks_mod, "LOGGER", logger_mock)
    return export_mock, logger_mock


def test_c2_event_not_found(monkeypatch):
    # L27->L28 (T)
    _, logger_mock = _patch_deps(monkeypatch, event=None)
    assert task_export_schedule_html(event_id=1) is None
    logger_mock.error.assert_called_once()


def test_c2_event_no_schedule(monkeypatch):
    # L27->L31 (F), L32->L33 (T)
    event = SimpleNamespace(slug="demo", current_schedule=None)
    _, logger_mock = _patch_deps(monkeypatch, event=event)
    assert task_export_schedule_html(event_id=1) is None
    logger_mock.error.assert_called_once()


def test_c2_cached_file_missing(monkeypatch):
    # L32->L38 (F), L39->L40 (T)
    event = SimpleNamespace(slug="demo", current_schedule=object())
    _, logger_mock = _patch_deps(monkeypatch, event=event, cached_file=None)
    assert task_export_schedule_html(event_id=1, cached_file_id="missing") is None
    logger_mock.error.assert_called_once()


def test_c2_no_cached_file_exports_and_returns_none(monkeypatch):
    # L39->L43 (F), L45->exit (F)
    event = SimpleNamespace(slug="demo", current_schedule=object())
    export_mock, _ = _patch_deps(monkeypatch, event=event, cached_file=None)
    assert task_export_schedule_html(event_id=1, cached_file_id=None) is None
    export_mock.assert_called_once_with(event, as_zip=True)


def test_c2_cached_file_success(monkeypatch, tmp_path):
    # L39->L43 (F), L45->L46 (T), try succeeds
    event = SimpleNamespace(slug="demo", current_schedule=object())
    zip_path = tmp_path / "ok.zip"
    zip_path.write_bytes(b"zipbytes")
    cached_file = SimpleNamespace(
        filename="ok.zip",
        file=SimpleNamespace(save=MagicMock()),
    )
    _patch_deps(monkeypatch, event=event, cached_file=cached_file, zip_path=zip_path)

    assert task_export_schedule_html(event_id=1, cached_file_id="cf-ok") == "cf-ok"
    cached_file.file.save.assert_called_once()
    assert not zip_path.exists()


def test_c2_cached_file_zip_not_found(monkeypatch, tmp_path):
    # L45->L46 (T), except FileNotFoundError (L51->L53)
    event = SimpleNamespace(slug="demo", current_schedule=object())
    cached_file = SimpleNamespace(
        filename="missing.zip",
        file=SimpleNamespace(save=MagicMock()),
    )
    _, logger_mock = _patch_deps(
        monkeypatch,
        event=event,
        cached_file=cached_file,
        zip_path=tmp_path / "does_not_exist.zip",
    )

    assert task_export_schedule_html(event_id=1, cached_file_id="cf-miss") is None
    logger_mock.exception.assert_called_once()
```
