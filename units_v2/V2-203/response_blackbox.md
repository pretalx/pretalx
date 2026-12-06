# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-203` (`ScheduleMixin.dispatch`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_203_ScheduleMixin_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài tham số version (request.GET.get('version')) | Độ dài chuỗi (bước nhảy 1 ký tự) | 3 ký tự ('1.0') | 0 (''), 1 ('1') (không thể < 0) |

*Các biến còn lại chỉ là trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên đường dẫn hiện tại (request.resolver_match.url_name).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số version (request.GET.get('version')) | P1: không có hoặc rỗng (None hoặc '') → gọi super().dispatch; P2: chuỗi khác rỗng ('1.0') → chuyển hướng 301 khi tạo được URL | không có |
| Tên đường dẫn hiện tại (request.resolver_match.url_name) | P1: tên đường dẫn hỗ trợ phiên bản ('schedule') → tạo được URL đích | P2: tên đường dẫn không khớp khi reverse ('unknown') → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-203-BB-01` | Phân hoạch | version: P1 (không có); url_name: P1 | request.GET = {} | view.dispatch(request, event='conf') | Trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-02` | Phân hoạch | version: P2 (có version hợp lệ); url_name: P1 | request.GET = {'version': '1.0'}, reverse trả về '/conf/schedule/v/1.0/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1.0/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-03` | Phân hoạch | version: P2; url_name: P2 (NoReverseMatch) | request.GET = {'version': 'bad'}, reverse ném NoReverseMatch | view.dispatch(request, event='conf') | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-04` | Biên | len(version) = 0 ('') | request.GET = {'version': ''} | view.dispatch(request, event='conf') | Không redirect; trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-05` | Cận biên | len(version) = 1 ('1') | request.GET = {'version': '1'}, reverse trả về '/conf/schedule/v/1/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1/' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_203_ScheduleMixin_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_203_ScheduleMixin_dispatch.py
"""V2-203 (ScheduleMixin.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.GET.get('version'), request.GET.get("version")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.http import Http404, HttpResponsePermanentRedirect
from django.urls import NoReverseMatch
from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleMixin
from django.http import HttpResponsePermanentRedirect

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _BaseView:
    def dispatch(self, request, *args, **kwargs):
        return ("SUPER_DISPATCH", request, args, kwargs)

class _DummyScheduleView(ScheduleMixin, _BaseView):
    pass

def test_V2_203_BB_01_no_version_delegates_to_super():
    request = SimpleNamespace(GET={}, resolver_match=SimpleNamespace(url_name="schedule"))
    view = _DummyScheduleView()

    result = view.dispatch(request, event="conf")

    assert result == ("SUPER_DISPATCH", request, (), {"event": "conf"})

def test_V2_203_BB_02_with_version_redirects_301(monkeypatch):
    mock_reverse = MagicMock(return_value="/conf/schedule/v/1.0/")
    monkeypatch.setattr(schedule_module, "reverse", mock_reverse)
    request = SimpleNamespace(
        GET={"version": "1.0"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    view = _DummyScheduleView()

    response = view.dispatch(request, event="conf")

    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response.status_code == 301
    assert response["Location"] == "/conf/schedule/v/1.0/"
    mock_reverse.assert_called_once_with(
        "agenda:versioned-schedule",
        args=(),
        kwargs={"event": "conf", "version": "1.0"},
    )

def test_V2_203_BB_03_no_reverse_match_raises_404(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(side_effect=NoReverseMatch("bad")),
    )
    request = SimpleNamespace(
        GET={"version": "bad"},
        resolver_match=SimpleNamespace(url_name="unknown"),
    )
    view = _DummyScheduleView()

    with pytest.raises(Http404):
        view.dispatch(request, event="conf")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_203_BB_04_boundary_empty_version_calls_super():
    request = SimpleNamespace(
        GET={"version": ""},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    assert _DummyScheduleView().dispatch(request, event="conf") == (
        "SUPER_DISPATCH",
        request,
        (),
        {"event": "conf"},
    )

def test_V2_203_BB_05_near_boundary_one_char_version_redirects(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(return_value="/conf/schedule/v/1/"),
    )
    request = SimpleNamespace(
        GET={"version": "1"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    response = _DummyScheduleView().dispatch(request, event="conf")
    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response.status_code == 301
    assert response["Location"] == "/conf/schedule/v/1/"
```
