# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-104` (`check_celery`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/checks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_104_check_celery.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| App_configs | P1: None / [] (falsy); P2: danh sách không rỗng (truthy) | — |
| Settings.CELERY_TASK_ALWAYS_EAGER | P1: True; P2: False | — |
| Settings.CELERY_RESULT_BACKEND | P1: '' / None (chưa cấu hình); P2: chuỗi URL hợp lệ (đã cấu hình) | — |
| Trạng thái kết nối broker | P1: kết nối thành công (llen trả về số nguyên); P2: ném OSError | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-104-BB-01` | Phân hoạch | app_configs: P2 (không rỗng) | CELERY_TASK_ALWAYS_EAGER=False, CELERY_RESULT_BACKEND='' | check_celery(app_configs=[object()]) | Trả về [] (bỏ qua kiểm tra) | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-02` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P1 (True) | CELERY_RESULT_BACKEND='' | check_celery(app_configs=None) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-03` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P1 ('') | — | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=ERROR, id='pretalx.E001', hint chứa '#the-celery-section' | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-04` | Phân hoạch | app_configs: P1 ([]); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P1 (thành công) | client.llen('celery') trả về 0 | check_celery(app_configs=[]) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-104-BB-05` | Phân hoạch | app_configs: P1 (None); ALWAYS_EAGER: P2 (False); RESULT_BACKEND: P2; Broker: P2 (OSError) | broker_connection() ném OSError('Connection refused') | check_celery(app_configs=None) | Trả về 1 CheckMessage với level=WARNING, id='pretalx.W002', hint='Connection refused' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_104_check_celery.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_104_check_celery.py
"""V2-104 (check_celery) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): app_configs, settings.CELERY_TASK_ALWAYS_EAGER, settings.CELERY_RESULT_BACKEND, Trạng thái kết nối broker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.checks import ERROR, WARNING

from pretalx.common import checks

pytestmark = pytest.mark.unit

def test_V2_104_BB_01_non_empty_app_configs_returns_empty(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(app_configs=[object()]) == []

def test_V2_104_BB_02_always_eager_returns_empty(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = True
    settings.CELERY_RESULT_BACKEND = ""
    assert checks.check_celery(app_configs=None) == []

def test_V2_104_BB_03_missing_result_backend_returns_e001(settings):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = ""
    result = checks.check_celery(app_configs=None)
    assert len(result) == 1
    assert result[0].level == ERROR
    assert result[0].id == "pretalx.E001"
    assert "#the-celery-section" in result[0].hint

def test_V2_104_BB_04_broker_connection_success_returns_empty(settings, monkeypatch):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost:6379/1"
    llen_calls = []

    fake_client = SimpleNamespace(llen=lambda queue: llen_calls.append(queue) or 0)
    fake_channel = SimpleNamespace(client=fake_client)
    fake_conn = SimpleNamespace(channel=lambda: fake_channel)
    monkeypatch.setattr(checks.app, "broker_connection", lambda: fake_conn)

    assert checks.check_celery(app_configs=[]) == []
    assert llen_calls == ["celery"]

def test_V2_104_BB_05_broker_oserror_returns_w002(settings, monkeypatch):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    settings.CELERY_RESULT_BACKEND = "redis://localhost:6379/1"

    def raise_oserror():
        raise OSError("Connection refused")

    monkeypatch.setattr(checks.app, "broker_connection", raise_oserror)

    result = checks.check_celery(app_configs=None)
    assert len(result) == 1
    assert result[0].level == WARNING
    assert result[0].id == "pretalx.W002"
    assert result[0].hint == "Connection refused"
```
