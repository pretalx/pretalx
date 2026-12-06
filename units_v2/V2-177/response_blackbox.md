# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-177` (`DashboardEventListView.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_177_DashboardEventListView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày kết thúc sự kiện (event.date_to) | Ngày (bước nhảy 1 ngày) | 2026-06-20 | 2026-06-14 (hôm qua, today - 1), 2026-06-15 (hôm nay, today), 2026-06-16 (ngày mai, today + 1) |
| Số sự kiện trong self.queryset | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | 0 sự kiện (rỗng, không thể < 0), 1 sự kiện, 2 sự kiện |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng đang đăng nhập (`self.request.user`), Tham số bổ sung (`**kwargs`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách sự kiện quản lý (self.queryset) | P1: danh sách rỗng [] → current_orga_events và past_orga_events đều rỗng; P2: danh sách có ít nhất 1 sự kiện → phân loại từng sự kiện theo date_to | Không có |
| Ngày kết thúc sự kiện (event.date_to) | P1: lớn hơn hoặc bằng ngày hiện tại (date_to >= today) → chèn vào đầu current_orga_events; P2: nhỏ hơn ngày hiện tại (date_to < today) → thêm vào cuối past_orga_events | Không có |
| Người dùng đang đăng nhập (self.request.user) | P1: đối tượng người dùng hợp lệ → truyền vào speaker_events_for_user để gán speaker_events | Không có |
| Tham số bổ sung (**kwargs) | P1: không có hoặc có cặp khóa bổ sung (vd extra='x') → chuyển tiếp sang super().get_context_data | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-177-BB-01` | Phân hoạch yếu | queryset: P1 (rỗng); user: P1; kwargs: P1 | today=2026-06-15; speaker_events_for_user trả về ["spk1"] | self.queryset=[], extra="x" | current_orga_events=[], past_orga_events=[], speaker_events=["spk1"], extra="x" | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-02` | Phân hoạch yếu | queryset: P2; event.date_to: P1 (chỉ current) | today=2026-06-15 | self.queryset=[e1(2026-06-20), e2(2026-07-01)] | current_orga_events=[e2, e1] (đảo ngược do insert(0, ...)), past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-03` | Phân hoạch yếu | queryset: P2; event.date_to: P2 (chỉ past) | today=2026-06-15 | self.queryset=[p1(2026-05-01), p2(2026-06-01)] | current_orga_events=[], past_orga_events=[p1, p2] (giữ thứ tự) | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-04` | Phân hoạch yếu | queryset: P2; event.date_to: P1 + P2 (hỗn hợp) | today=2026-06-15 | self.queryset=[c1(2026-06-15), p1(2026-06-10), c2(2026-06-20)] | current_orga_events=[c2, c1], past_orga_events=[p1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-05` | Biên | event.date_to == today (2026-06-15) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-15)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-06` | Cận biên | event.date_to == today - 1 ngày (2026-06-14) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-14)] | current_orga_events=[], past_orga_events=[e] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-07` | Cận biên | event.date_to == today + 1 ngày (2026-06-16) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-16)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-08` | Biên | len(self.queryset) == 0 (min=0) | now().date() == 2026-06-15 | self.queryset=[] | current_orga_events=[], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-09` | Cận biên | len(self.queryset) == 2 (2 sự kiện current) | now().date() == 2026-06-15 | self.queryset=[e1(2026-06-15), e2(2026-06-16)] | current_orga_events=[e2, e1], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-10` | Cận biên | len(self.queryset) == 1 (min+1, 1 sự kiện tại nom) | now().date() == 2026-06-15 | self.queryset=[e1(2026-06-20)] | current_orga_events=[e1], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_177_DashboardEventListView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_177_DashboardEventListView_get_context_data.py
"""V2-177 (DashboardEventListView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.queryset` (phân loại theo `event.date_to` so với `now().date()`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import date, datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import DashboardEventListView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _setup(monkeypatch, events, speaker_events=None):
    fixed_now = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    spk_stub = MagicMock(return_value=speaker_events if speaker_events is not None else [])
    monkeypatch.setattr(dashboard, "speaker_events_for_user", spk_stub)

    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    user = SimpleNamespace(pk=1)
    view.request = SimpleNamespace(user=user)
    return view, user, spk_stub

def test_V2_177_BB_01_empty_queryset(monkeypatch):
    view, user, spk_stub = _setup(monkeypatch, [], speaker_events=["spk1"])

    ctx = view.get_context_data(extra="x")

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []
    assert ctx["speaker_events"] == ["spk1"]
    assert ctx["extra"] == "x"
    spk_stub.assert_called_once_with(user)

def test_V2_177_BB_02_only_current_events_reversed_order(monkeypatch):
    e1 = SimpleNamespace(slug="e1", date_to=date(2026, 6, 20))
    e2 = SimpleNamespace(slug="e2", date_to=date(2026, 7, 1))
    view, _, _ = _setup(monkeypatch, [e1, e2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e2, e1]
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_03_only_past_events_preserved_order(monkeypatch):
    p1 = SimpleNamespace(slug="p1", date_to=date(2026, 5, 1))
    p2 = SimpleNamespace(slug="p2", date_to=date(2026, 6, 1))
    view, _, _ = _setup(monkeypatch, [p1, p2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [p1, p2]

def test_V2_177_BB_04_mixed_current_and_past_events(monkeypatch):
    c1 = SimpleNamespace(slug="c1", date_to=date(2026, 6, 15))
    p1 = SimpleNamespace(slug="p1", date_to=date(2026, 6, 10))
    c2 = SimpleNamespace(slug="c2", date_to=date(2026, 6, 20))
    view, _, _ = _setup(monkeypatch, [c1, p1, c2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [c2, c1]
    assert ctx["past_orga_events"] == [p1]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run(monkeypatch, events):
    fixed_now = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    monkeypatch.setattr(dashboard, "speaker_events_for_user", lambda user: [])

    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    return view.get_context_data()

def test_V2_177_BB_05_boundary_date_to_equals_today(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 15))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == [e]
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_06_near_boundary_date_to_yesterday(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 14))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [e]

def test_V2_177_BB_07_near_boundary_date_to_tomorrow(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 16))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == [e]
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_08_boundary_zero_events(monkeypatch):
    ctx = _run(monkeypatch, [])
    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_09_near_boundary_two_current_events(monkeypatch):
    e1 = SimpleNamespace(date_to=date(2026, 6, 15))
    e2 = SimpleNamespace(date_to=date(2026, 6, 16))
    ctx = _run(monkeypatch, [e1, e2])
    assert ctx["current_orga_events"] == [e2, e1]
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_10_near_boundary_one_current_event(monkeypatch):
    e1 = SimpleNamespace(date_to=date(2026, 6, 20))
    ctx = _run(monkeypatch, [e1])
    assert ctx["current_orga_events"] == [e1]
    assert ctx["past_orga_events"] == []
```
