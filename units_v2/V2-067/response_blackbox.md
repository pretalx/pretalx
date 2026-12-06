# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-067` (`task_export_schedule_html`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/tasks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_067_task_export_schedule_html.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event_id | P1: Event tồn tại và có current_schedule | P2: Event không tồn tại → trả về None; P3: Event tồn tại nhưng current_schedule=None → trả về None |
| Cached_file_id | P1: None → xuất HTML zip trả về None; P2: tồn tại CachedFile và file zip tạo thành công → lưu vào CachedFile trả về cached_file_id | P3: có cached_file_id nhưng không tìm thấy CachedFile → trả về None; P4: tồn tại CachedFile nhưng file zip bị thiếu (FileNotFoundError) → trả về None |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-067-BB-01` | Phân hoạch | event_id: P2 (không tồn tại) | Event query trả về None | event_id=999, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-02` | Phân hoạch | event_id: P3 (không có schedule) | Event tồn tại, current_schedule=None | event_id=1, cached_file_id=None | Ghi LOGGER.error, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-03` | Phân hoạch | event_id: P1; cached_file_id: P3 (không tìm thấy CachedFile) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id='cf-missing' | Ghi LOGGER.error, không gọi export_event_html, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-04` | Phân hoạch | event_id: P1; cached_file_id: P1 (None) | Event có schedule, CachedFile query trả về None | event_id=1, cached_file_id=None | Gọi export_event_html(event, as_zip=True), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-05` | Phân hoạch | event_id: P1; cached_file_id: P2 (có CachedFile & file zip) | Event có schedule, CachedFile tồn tại, file zip tồn tại | event_id=1, cached_file_id='cf-1' | Lưu file vào cached_file.file, xóa file zip tạm, trả về 'cf-1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-067-BB-06` | Phân hoạch | event_id: P1; cached_file_id: P4 (thiếu file zip) | Event có schedule, CachedFile tồn tại, zip_path không tồn tại | event_id=1, cached_file_id='cf-1' | Ghi LOGGER.exception, trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_067_task_export_schedule_html.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_067_task_export_schedule_html.py
"""V2-067 (task_export_schedule_html) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event_id, cached_file_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

    fake_event_qs = SimpleNamespace(
        prefetch_related=lambda *a, **kw: SimpleNamespace(
            filter=lambda **fkw: SimpleNamespace(first=lambda: event)
        )
    )
    monkeypatch.setattr(Event, "objects", fake_event_qs)

    fake_cf_qs = SimpleNamespace(
        filter=lambda **fkw: SimpleNamespace(first=lambda: cached_file)
    )
    monkeypatch.setattr(CachedFile, "objects", fake_cf_qs)

    export_mock = MagicMock()
    monkeypatch.setattr(html_export_mod, "export_event_html", export_mock)
    monkeypatch.setattr(html_export_mod, "get_export_zip_path", lambda ev: zip_path)

    logger_mock = MagicMock()
    monkeypatch.setattr(tasks_mod, "LOGGER", logger_mock)
    return export_mock, logger_mock

def test_v2_067_bb_01_event_not_found(monkeypatch):
    export_mock, logger_mock = _patch_deps(monkeypatch, event=None)

    result = task_export_schedule_html(event_id=999, cached_file_id=None)

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_02_event_has_no_schedule(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=None)
    export_mock, logger_mock = _patch_deps(monkeypatch, event=event)

    result = task_export_schedule_html(event_id=1, cached_file_id=None)

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_03_cached_file_id_not_found(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    export_mock, logger_mock = _patch_deps(monkeypatch, event=event, cached_file=None)

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-missing")

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_04_no_cached_file_exports_html(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    export_mock, _ = _patch_deps(monkeypatch, event=event, cached_file=None)

    result = task_export_schedule_html(event_id=1, cached_file_id=None)

    assert result is None
    export_mock.assert_called_once_with(event, as_zip=True)

def test_v2_067_bb_05_cached_file_saved_and_zip_unlinked(monkeypatch, tmp_path):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    zip_path = tmp_path / "export.zip"
    zip_path.write_bytes(b"PK\x03\x04fake")
    saved = []
    cached_file = SimpleNamespace(
        filename="schedule.zip",
        file=SimpleNamespace(save=lambda name, file_obj: saved.append((name, file_obj.read()))),
    )
    export_mock, _ = _patch_deps(
        monkeypatch, event=event, cached_file=cached_file, zip_path=zip_path
    )

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-1")

    assert result == "cf-1"
    export_mock.assert_called_once_with(event, as_zip=True)
    assert saved == [("schedule.zip", b"PK\x03\x04fake")]
    assert not zip_path.exists()

def test_v2_067_bb_06_zip_missing_logs_exception_returns_none(monkeypatch, tmp_path):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    zip_path = tmp_path / "missing.zip"
    cached_file = SimpleNamespace(
        filename="schedule.zip",
        file=SimpleNamespace(save=MagicMock()),
    )
    _, logger_mock = _patch_deps(
        monkeypatch, event=event, cached_file=cached_file, zip_path=zip_path
    )

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-1")

    assert result is None
    logger_mock.exception.assert_called_once()
    cached_file.file.save.assert_not_called()
```
