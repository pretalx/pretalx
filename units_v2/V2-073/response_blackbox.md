# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-073` (`get_image_for_model`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/image.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_073_get_image_for_model.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Model | P1: 'Submission' (gọi select_related('event')); P2: 'Answer' (gọi select_related 4 quan hệ); P3: 'Event' hoặc 'Profilepicture' (không gọi select_related) | P4: tên model không hợp lệ (vd 'Unknown', 'ProfilePicture') → trả về None |
| Pk | P1: tìm thấy bản ghi (queryset.first() != None) | P2: không tìm thấy bản ghi (queryset.first() == None) → trả về None |
| Field | P1: thuộc tính tồn tại và truthy → trả về giá trị; P2: thuộc tính không tồn tại hoặc falsy ('', None) → trả về None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-073-BB-01` | Phân hoạch | model: P4 (không hợp lệ) | - | model='Unknown', pk=1, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-02` | Phân hoạch | model: P1 ('Submission'); pk: P1; field: P1 | Submission(pk=1, image='sub.png') tồn tại | model='Submission', pk=1, field='image' | Gọi select_related('event'), trả về 'sub.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-03` | Phân hoạch | model: P2 ('Answer'); pk: P1; field: P1 | Answer(pk=2, answer_file='ans.png') tồn tại | model='Answer', pk=2, field='answer_file' | Gọi select_related('question__event', 'submission', 'speaker', 'review'), trả về 'ans.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-04` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P1 | Event(pk=3, header_image='hdr.png') tồn tại | model='Event', pk=3, field='header_image' | Không gọi select_related, trả về 'hdr.png' | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-05` | Phân hoạch | model: P3 ('Profilepicture'); pk: P2 (không tìm thấy) | ProfilePicture query trả về None | model='Profilepicture', pk=999, field='image' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-073-BB-06` | Phân hoạch | model: P3 ('Event'); pk: P1; field: P2 (falsy / không tồn tại) | Event(pk=3, header_image='') tồn tại | model='Event', pk=3, field='header_image' và field='missing' | Trả về None cho cả hai trường hợp | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_073_get_image_for_model.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_073_get_image_for_model.py
"""V2-073 (get_image_for_model) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): model, pk, field
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext

from types import SimpleNamespace

import pytest

from pretalx.common import image as image_mod

from pretalx.common.image import get_image_for_model

pytestmark = pytest.mark.unit

class _FakeQuerySet:
    def __init__(self, instance):
        self._instance = instance
        self.select_related_calls = []

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def first(self):
        return self._instance

def _patch_model(monkeypatch, attr_name, instance):
    monkeypatch.setattr(image_mod, "scopes_disabled", lambda: nullcontext())
    qs = _FakeQuerySet(instance)
    fake_cls = SimpleNamespace(
        objects=SimpleNamespace(filter=lambda **kw: qs)
    )
    monkeypatch.setattr(image_mod, attr_name, fake_cls)
    return qs

def test_v2_073_bb_01_invalid_model_returns_none():
    assert get_image_for_model(model="Unknown", pk=1, field="image") is None

def test_v2_073_bb_02_submission_uses_select_related_event(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Submission", SimpleNamespace(image="sub.png")
    )

    result = get_image_for_model(model="Submission", pk=1, field="image")

    assert result == "sub.png"
    assert qs.select_related_calls == [("event",)]

def test_v2_073_bb_03_answer_uses_select_related_relations(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Answer", SimpleNamespace(answer_file="ans.png")
    )

    result = get_image_for_model(model="Answer", pk=2, field="answer_file")

    assert result == "ans.png"
    assert qs.select_related_calls == [
        ("question__event", "submission", "speaker", "review")
    ]

def test_v2_073_bb_04_event_returns_field_without_select_related(monkeypatch):
    qs = _patch_model(
        monkeypatch, "Event", SimpleNamespace(header_image="hdr.png")
    )

    result = get_image_for_model(model="Event", pk=3, field="header_image")

    assert result == "hdr.png"
    assert qs.select_related_calls == []

def test_v2_073_bb_05_profilepicture_not_found_returns_none(monkeypatch):
    _patch_model(monkeypatch, "ProfilePicture", None)

    assert get_image_for_model(model="Profilepicture", pk=999, field="image") is None

def test_v2_073_bb_06_falsy_or_missing_field_returns_none(monkeypatch):
    _patch_model(monkeypatch, "Event", SimpleNamespace(header_image=""))

    assert get_image_for_model(model="Event", pk=3, field="header_image") is None
    assert get_image_for_model(model="Event", pk=3, field="missing") is None
```
