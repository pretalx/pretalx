# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-359` (`submitters_for_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/queries/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_359_submitters_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng Event có submissions.all() | P2: None (không có submissions) → AttributeError |
| Include_bare | P1: False (mặc định) → chỉ lọc Q(submissions__in=...); P2: True → gộp thêm Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-359-BB-01` | Phân hoạch | event: P1; include_bare: P1 | SpeakerProfile.objects.filter được stub trả về fake queryset ghi nhận chuỗi gọi | submitters_for_event(event) (include_bare=False) | filter nhận Q(submissions__in=subs) và event=event; gọi select_related("event", "user", "profile_picture"), order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-02` | Phân hoạch | event: P1; include_bare: P2 | SpeakerProfile.objects.filter được stub | submitters_for_event(event, include_bare=True) | filter nhận Q(submissions__in=subs) \| Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) và event=event; gọi đầy đủ select_related, order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-03` | Phân hoạch | event: P2 | Không cần stub | submitters_for_event(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_359_submitters_for_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_359_submitters_for_event.py
"""V2-359 (submitters_for_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, include_bare
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db.models import Q

from pretalx.person.domain.queries import profile as profile_queries

from pretalx.person.domain.queries.profile import submitters_for_event

from pretalx.person.enums import SpeakerProfileOrigin

pytestmark = pytest.mark.unit

class _FakeQS:
    def __init__(self):
        self.calls = []

    def select_related(self, *fields):
        self.calls.append(("select_related", fields))
        return self

    def order_by(self, *fields):
        self.calls.append(("order_by", fields))
        return self

    def distinct(self):
        self.calls.append(("distinct", ()))
        return self

def test_V2_359_BB_01(monkeypatch):
    subs_sentinel = ["sub-1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs_sentinel))
    qs = _FakeQS()
    captured = {}

    def fake_filter(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return qs

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    result = submitters_for_event(event)

    assert result is qs
    assert captured["args"] == (Q(submissions__in=subs_sentinel),)
    assert captured["kwargs"] == {"event": event}
    assert qs.calls == [
        ("select_related", ("event", "user", "profile_picture")),
        ("order_by", ("id",)),
        ("distinct", ()),
    ]

def test_V2_359_BB_02(monkeypatch):
    subs_sentinel = ["sub-1"]
    event = SimpleNamespace(submissions=SimpleNamespace(all=lambda: subs_sentinel))
    qs = _FakeQS()
    captured = {}

    def fake_filter(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return qs

    monkeypatch.setattr(profile_queries.SpeakerProfile.objects, "filter", fake_filter)

    result = submitters_for_event(event, include_bare=True)

    expected_q = Q(submissions__in=subs_sentinel) | Q(
        submissions__isnull=True,
        origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT),
    )
    assert result is qs
    assert captured["args"] == (expected_q,)
    assert captured["kwargs"] == {"event": event}
    assert qs.calls == [
        ("select_related", ("event", "user", "profile_picture")),
        ("order_by", ("id",)),
        ("distinct", ()),
    ]

def test_V2_359_BB_03():
    with pytest.raises(AttributeError):
        submitters_for_event(None)
```
