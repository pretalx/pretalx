# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-204` (`ExporterView.get`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_204_ExporterView_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.exporter / tham số bổ sung['name'] | P1: self.exporter có giá trị → ưu tiên self.exporter; P2: self.exporter là None và có kwargs['name'] → dùng kwargs['name'] | P3: self.exporter là None và thiếu kwargs['name'] → KeyError |
| Self.schedule / request.event.wip_schedule | P1: self.schedule có giá trị → dùng self.schedule; P2: self.schedule là None → fallback request.event.wip_schedule | không có |
| Kết quả exporter | P1: trả về response hợp lệ (truthy) → trả về response | P2: trả về None (không tìm thấy) → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-204-BB-01` | Phân hoạch | exporter: P1; schedule: P1; response: P1 | self.exporter='schedule.json', self.schedule=sched, stub trả về HttpResponse | ExporterView.get(view, request) | Trả về response, gọi exporter với ('schedule.json', sched) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-02` | Phân hoạch | exporter: P2; schedule: P2; response: P1 | self.exporter=None, self.schedule=None, wip_schedule=wip | ExporterView.get(view, request, name='schedule.xml') | Trả về response, gọi exporter với ('schedule.xml', wip) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-03` | Phân hoạch | exporter: P1; schedule: P1; response: P2 | stub trả về None | ExporterView.get(view, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-04` | Phân hoạch | exporter: P3 (Invalid) | self.exporter=None, thiếu kwargs['name'] | ExporterView.get(view, request) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_204_ExporterView_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_204_ExporterView_get.py
"""V2-204 (ExporterView.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.exporter / kwargs['name'], self.schedule / request.event.wip_schedule, Kết quả exporter
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404, HttpResponse

from pretalx.agenda.views import schedule as schedule_module

from pretalx.agenda.views.schedule import ExporterView

def test_V2_204_BB_01_uses_self_exporter_and_schedule(monkeypatch):
    expected = HttpResponse("ok")
    stub = MagicMock(return_value=expected)
    monkeypatch.setattr(schedule_module, "get_schedule_exporter_content", stub)

    sched = SimpleNamespace(version="1.0")
    wip = SimpleNamespace(version=None)
    view = SimpleNamespace(exporter="schedule.json", schedule=sched)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=wip))

    result = ExporterView.get(view, request)

    assert result is expected
    stub.assert_called_once_with(request, "schedule.json", sched)

def test_V2_204_BB_02_falls_back_to_kwargs_name_and_wip_schedule(monkeypatch):
    expected = HttpResponse("<xml/>")
    stub = MagicMock(return_value=expected)
    monkeypatch.setattr(schedule_module, "get_schedule_exporter_content", stub)

    wip = SimpleNamespace(version=None)
    view = SimpleNamespace(exporter=None, schedule=None)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=wip))

    result = ExporterView.get(view, request, name="schedule.xml")

    assert result is expected
    stub.assert_called_once_with(request, "schedule.xml", wip)

def test_V2_204_BB_03_missing_response_raises_404(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "get_schedule_exporter_content",
        MagicMock(return_value=None),
    )
    view = SimpleNamespace(exporter="missing.ext", schedule=SimpleNamespace())
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    with pytest.raises(Http404):
        ExporterView.get(view, request)

def test_V2_204_BB_04_missing_exporter_and_kwargs_name_raises_key_error():
    view = SimpleNamespace(exporter=None, schedule=SimpleNamespace())
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    with pytest.raises(KeyError):
        ExporterView.get(view, request)
```
