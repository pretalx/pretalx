# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-373` (`get_full_notifications`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/domain/notifications.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_373_get_full_notifications.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.current_schedule | P1: có | P2: None |
| Speaker | P1: speaker có talk; P2: speaker không có talk trong lịch hiện tại | P3: None |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-373-BB-01` | Phân hoạch | current: P1; speaker: P1 | current_schedule có slot A (sp), slot B (người khác) | get_full_notifications(sp, event) | create = queryset chỉ chứa slot A; update == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-02` | Phân hoạch | current: P1; speaker: P2 | sp chỉ có talk ở WIP | get_full_notifications(sp, event) | create rỗng; update [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-03` | Phân hoạch | current: P2 | Event chưa release | get_full_notifications(sp, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-373-BB-04` | Phân hoạch | speaker: P3 | Event đã release | get_full_notifications(None, event) | {'create': [], 'update': []} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_373_get_full_notifications.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_373_get_full_notifications.py
"""V2-373 (get_full_notifications) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.current_schedule, speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.schedule.domain.notifications import get_full_notifications


class _StubTalkSlotQuerySet:
    def __init__(self, slots):
        self._slots = list(slots)

    def filter(self, *, submission__speakers):
        return [
            slot
            for slot in self._slots
            if submission__speakers in slot.submission.speakers
        ]


def _make_slot(pk, *speakers):
    return SimpleNamespace(
        pk=pk,
        submission=SimpleNamespace(speakers=list(speakers)),
    )


def test_V2_373_BB_01():
    sp = SimpleNamespace(pk=1)
    other = SimpleNamespace(pk=2)
    sa = _make_slot(10, sp)
    sb = _make_slot(11, other)
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([sa, sb]),
        ),
    )

    res = get_full_notifications(sp, event)

    assert list(res["create"]) == [sa]
    assert res["update"] == []


def test_V2_373_BB_02():
    sp = SimpleNamespace(pk=1)
    wip_slot = _make_slot(12, sp)
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([]),
        ),
        wip_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([wip_slot]),
        ),
    )

    res = get_full_notifications(sp, event)

    assert list(res["create"]) == []
    assert res["update"] == []


def test_V2_373_BB_03():
    sp = SimpleNamespace(pk=1)
    event = SimpleNamespace(current_schedule=None)

    assert get_full_notifications(sp, event) == {"create": [], "update": []}


def test_V2_373_BB_04():
    event = SimpleNamespace(
        current_schedule=SimpleNamespace(
            scheduled_talks=_StubTalkSlotQuerySet([]),
        ),
    )

    assert get_full_notifications(None, event) == {"create": [], "update": []}
```
