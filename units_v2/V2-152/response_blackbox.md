# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-152` (`StaleTolerantGenericForeignKeyDescriptor.__get__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: None (truy cập qua class) → super | — |
| Content type của instance | P1: model còn cài đặt; P2: content_type_id None | P3: model đã bị gỡ (model_class() None) → None |
| Instance._state.fetch_mode | P1: khác FETCH_RAISE; P2: FETCH_RAISE → tạm đổi FETCH_ONE | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-152-BB-01` | Phân hoạch | instance: P1 | - | ActivityLog.content_object (truy cập qua class) | Trả về chính descriptor (hành vi của GenericForeignKeyDescriptor) | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-02` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P1 | log trỏ Submission tồn tại; fetch_mode mặc định | log.content_object | Trả về đối tượng Submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-03` | Phân hoạch | content type của instance: P2; instance._state.fetch_mode: P1 | log.content_type_id=None | log.content_object | Trả về None qua super() (không ném lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-04` | Phân hoạch | content type của instance: P1; instance._state.fetch_mode: P2 | log._state.fetch_mode=FETCH_RAISE, trỏ Submission tồn tại | log.content_object | Trả về Submission (không ném FieldFetchBlocked); sau đó fetch_mode khôi phục FETCH_RAISE | Đúng như kết quả mong đợi | **Pass** |
| `V2-152-BB-05` | Phân hoạch | content type của instance: P3 | ActivityLog có content_type trỏ ContentType của plugin đã gỡ | log.content_object | Trả về None; cache của field đặt None; không ném exception | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_152_StaleTolerantGenericForeignKeyDescriptor___get.py
"""V2-152 (StaleTolerantGenericForeignKeyDescriptor.__get__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, content type của instance, instance._state.fetch_mode
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.db import models

from pretalx.common.models import ActivityLog
from pretalx.common.models.fields import StaleTolerantGenericForeignKeyDescriptor
from pretalx.submission.models import Submission


def _stub_content_type(monkeypatch, model_cls, target_obj=None):
    ct = SimpleNamespace(
        model_class=lambda: model_cls,
        get_object_for_this_type=lambda using=None, pk=None: target_obj,
    )
    monkeypatch.setattr(
        ActivityLog.content_object.field,
        "get_content_type",
        lambda id=None, obj=None, using=None: ct,
    )
    return ct


def test_V2_152_BB_01():
    assert isinstance(ActivityLog.content_object, StaleTolerantGenericForeignKeyDescriptor)


def test_V2_152_BB_02(monkeypatch):
    sub = Submission(pk=10, title="Talk")
    _stub_content_type(monkeypatch, Submission, target_obj=sub)
    log = ActivityLog(content_type_id=5, object_id=sub.pk, action_type="x")
    assert log.content_object == sub


def test_V2_152_BB_03():
    log = ActivityLog(content_type_id=None, object_id=1, action_type="x")
    assert log.content_object is None


def test_V2_152_BB_04(monkeypatch):
    sub = Submission(pk=10, title="Talk")
    _stub_content_type(monkeypatch, Submission, target_obj=sub)
    log = ActivityLog(content_type_id=5, object_id=sub.pk, action_type="x")
    log._state.fetch_mode = models.FETCH_RAISE
    assert log.content_object == sub
    assert log._state.fetch_mode is models.FETCH_RAISE


def test_V2_152_BB_05(monkeypatch):
    _stub_content_type(monkeypatch, None)
    log = ActivityLog(content_type_id=999, object_id=1, action_type="x")
    assert log.content_object is None
    assert ActivityLog.content_object.field.get_cached_value(log) is None
```
