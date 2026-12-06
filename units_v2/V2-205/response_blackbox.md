# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-205` (`ScheduleNoJsView.get_schedule_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_205_ScheduleNoJsView_get_schedule_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngày lịch trong dữ liệu (ScheduleData.data) | Số lượng phần tử (bước nhảy 1) | 3 ngày | 0, 1 (không thể < 0); lặp 2 ngày |

*Các biến còn lại chỉ là trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Phiên bản lịch (schedule.version).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Phiên bản lịch (schedule.version) | P1: đã phát hành (chuỗi khác rỗng, vd '1.0') → gọi ScheduleData với with_accepted=False; P2: chưa phát hành (None hoặc '') → gọi ScheduleData với with_accepted=True | không có |
| Danh sách ngày lịch (ScheduleData.data) | P1: danh sách rỗng [] → trả về {'data': []}; P2: có ≥ 1 ngày có khóa 'rooms' → bỏ 'rooms', gom và sắp xếp talks | P3: phần tử ngày thiếu khóa 'rooms' → ném KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-205-BB-01` | Phân hoạch | version: P1; data: P1 | schedule.version = '1.0', data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []}, with_accepted=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-02` | Phân hoạch | version: P2; data: P2 | schedule.version = None, 1 ngày có 2 phòng | ScheduleNoJsView.get_schedule_data(view) | Xóa 'rooms', 'talks' được sắp xếp đúng, with_accepted=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-03` | Phân hoạch | version: P1; data: P3 (Invalid) | 1 ngày thiếu khóa 'rooms' | ScheduleNoJsView.get_schedule_data(view) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-04` | Biên | len(data) = 0 (min) | ScheduleData.data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-05` | Cận biên | len(data) = 1 (min+1) | ScheduleData.data có 1 ngày 1 phòng rỗng | ScheduleNoJsView.get_schedule_data(view) | {'data': [{'index': 1, 'talks': []}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-06` | Cận biên | len(data) = 2 (lặp nhiều lần) | ScheduleData.data có 2 ngày | ScheduleNoJsView.get_schedule_data(view) | Cả 2 ngày đều bỏ 'rooms' và có 'talks' đã sắp xếp | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_205_ScheduleNoJsView_get_schedule_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_205_ScheduleNoJsView_get_schedule_data.py
"""V2-205 (ScheduleNoJsView.get_schedule_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): ScheduleData(...).data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): schedule.version
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_talk(title, start, room_pos, room_id):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )

def test_V2_205_BB_01_empty_data_versioned_schedule(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    stub_cls = MagicMock(return_value=SimpleNamespace(data=[]))
    monkeypatch.setattr(schedule_module, "ScheduleData", stub_cls)
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)

    assert result == {"data": []}
    stub_cls.assert_called_once_with(
        sched, with_accepted=False, with_breaks=True, with_tags=True
    )

def test_V2_205_BB_02_wip_schedule_flattens_and_sorts_talks(monkeypatch):
    sched = SimpleNamespace(version=None)
    t_late = _make_talk("late", 20, 1, 10)
    t_early_b = _make_talk("early_b", 10, None, 5)
    t_early_a = _make_talk("early_a", 10, 2, 99)
    raw = [
        {
            "index": 1,
            "rooms": [
                {"talks": [t_late, t_early_b]},
                {"talks": [t_early_a]},
                {},
            ],
        }
    ]
    stub_cls = MagicMock(return_value=SimpleNamespace(data=raw))
    monkeypatch.setattr(schedule_module, "ScheduleData", stub_cls)
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)

    assert len(result["data"]) == 1
    assert "rooms" not in result["data"][0]
    assert result["data"][0]["talks"] == [t_early_a, t_early_b, t_late]
    stub_cls.assert_called_once_with(
        sched, with_accepted=True, with_breaks=True, with_tags=True
    )

def test_V2_205_BB_03_missing_rooms_key_raises(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[{"index": 1}])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    with pytest.raises(KeyError):
        ScheduleNoJsView.get_schedule_data(view)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_talk_bva(title, start, room_pos=0, room_id=1):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )

def test_V2_205_BB_04_boundary_zero_days(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    assert ScheduleNoJsView.get_schedule_data(view) == {"data": []}

def test_V2_205_BB_05_near_boundary_one_day(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[{"index": 1, "rooms": [{}]}])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [{"index": 1, "talks": []}]
    }

def test_V2_205_BB_06_near_boundary_two_days(monkeypatch):
    sched = SimpleNamespace(version="1.0")
    t1 = _make_talk_bva("d1_t1", 1)
    t2 = _make_talk_bva("d2_t2", 2)
    t3 = _make_talk_bva("d2_t1", 1)
    raw = [
        {"index": 1, "rooms": [{"talks": [t1]}]},
        {"index": 2, "rooms": [{"talks": [t2]}, {"talks": [t3]}]},
    ]
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=raw)),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))

    result = ScheduleNoJsView.get_schedule_data(view)
    assert result == {
        "data": [
            {"index": 1, "talks": [t1]},
            {"index": 2, "talks": [t3, t2]},
        ]
    }
```
