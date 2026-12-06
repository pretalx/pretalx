# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-210` (`FeedbackWriteSerializer.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/feedback.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_210_FeedbackWriteSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: event có giá trị | P2: None (không có event trong context) |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-210-BB-01` | Phân hoạch | event: P1 | Event E có 2 talk đã xếp lịch và 2 speaker; talk T2 thuộc event khác | FeedbackWriteSerializer(context={'request': req với event=E}); data={'submission': T2.code, ...} | fields['submission'].queryset == E.talks; fields['speaker'].queryset == E.speakers; is_valid()=False với lỗi ở 'submission' (T2 không thuộc queryset) | Đúng như kết quả mong đợi | **Pass** |
| `V2-210-BB-02` | Phân hoạch | event: P2 | Không có request/event trong context | FeedbackWriteSerializer() | Không ném lỗi; queryset của submission/speaker giữ nguyên mặc định | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_210_FeedbackWriteSerializer___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_210_FeedbackWriteSerializer___init.py
"""V2-210 (FeedbackWriteSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from django.core.exceptions import ObjectDoesNotExist

from pretalx.api.serializers.feedback import FeedbackWriteSerializer
from pretalx.person.models import SpeakerProfile
from pretalx.submission.models import Submission


class _FakeQuerySet:
    def __init__(self, items, does_not_exist=ObjectDoesNotExist):
        self._items = list(items)
        self._does_not_exist = does_not_exist

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, item):
        return item in self._items

    def values_list(self, field, flat=False):
        values = [getattr(obj, field) for obj in self._items]
        return values if flat else [(val,) for val in values]

    def get(self, **kwargs):
        for obj in self._items:
            if all(getattr(obj, key) == val for key, val in kwargs.items()):
                return obj
        raise self._does_not_exist()


def test_V2_210_BB_01():
    t1 = SimpleNamespace(pk=1, code="TALK1")
    t1b = SimpleNamespace(pk=2, code="TALK2")
    t2 = SimpleNamespace(pk=99, code="OTHER1")
    sp1 = SimpleNamespace(pk=10, code="SP1")
    sp2 = SimpleNamespace(pk=11, code="SP2")
    event = SimpleNamespace(
        talks=_FakeQuerySet([t1, t1b], Submission.DoesNotExist),
        speakers=_FakeQuerySet([sp1, sp2], SpeakerProfile.DoesNotExist),
    )
    req = SimpleNamespace(
        event=event,
        query_params=SimpleNamespace(getlist=lambda *args: []),
    )
    ser = FeedbackWriteSerializer(
        data={"submission": t2.code, "review": "Nice"},
        context={"request": req},
    )
    assert set(ser.fields["submission"].queryset.values_list("pk", flat=True)) == set(
        event.talks.values_list("pk", flat=True)
    )
    assert t1 in ser.fields["submission"].queryset
    assert set(ser.fields["speaker"].queryset.values_list("pk", flat=True)) == set(
        event.speakers.values_list("pk", flat=True)
    )
    assert ser.is_valid() is False
    assert "submission" in ser.errors


def test_V2_210_BB_02():
    ser = FeedbackWriteSerializer()
    assert ser.fields["submission"].queryset.count() == 0
    assert ser.fields["speaker"].queryset.count() == 0
```
