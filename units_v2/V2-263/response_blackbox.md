# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-263` (`ObjectTypeFilter.get_choices`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_263_ObjectTypeFilter_get_choices.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số loại đối tượng nhật ký của sự kiện | Số lượng phần tử (bước nhảy 1) | 3 loại đối tượng | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên kiểm tra sắp xếp) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện (self.event).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện (self.event) | P1: Có đối tượng sự kiện hợp lệ; P2: Không có sự kiện (None) | không có |
| Số loại đối tượng nhật ký của sự kiện | P1: 0 loại đối tượng (trả về danh sách rỗng); P2: Từ 1 loại đối tượng trở lên (trả về danh sách lựa chọn sắp xếp tăng dần theo nhãn) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-263-BB-01` | Phân hoạch | self.event: P2 | self.event = None | ObjectTypeFilter.get_choices(fake) | Trả về [] và không truy vấn ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-02` | Phân hoạch | self.event: P1; số loại đối tượng: P1 | self.event = ev, ActivityLog/ContentType trả rỗng [] | ObjectTypeFilter.get_choices(fake) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-03` | Phân hoạch | self.event: P1; số loại đối tượng: P2 | self.event = ev, ContentType gồm id=2 (nhãn "Track") và id=1 (nhãn "Event") | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="1", label="Event"), FilterChoice(value="2", label="Track")] (đã sắp xếp tăng dần theo nhãn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-04` | Biên | số loại đối tượng = 0 (biên dưới, không thể < 0) | self.event = ev, ORM trả rỗng [] | ObjectTypeFilter.get_choices(fake) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-05` | Cận biên | số loại đối tượng = 1 (cận biên dưới) | self.event = ev, ORM trả [ct(id=10, label="Room")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="10", label="Room")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-06` | Cận biên | số loại đối tượng = 2 (kiểm tra sắp xếp) | self.event = ev, ORM trả [ct(id=5, label="Zeta"), ct(id=3, label="Alpha")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="3", label="Alpha"), FilterChoice(value="5", label="Zeta")] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_263_ObjectTypeFilter_get_choices.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_263_ObjectTypeFilter_get_choices.py
"""V2-263 (ObjectTypeFilter.get_choices) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.tables import log as log_module
from pretalx.common.tables.filters import FilterChoice
from pretalx.common.tables.log import ObjectTypeFilter

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _stub_orm(monkeypatch, content_types):
    ct_ids = [ct.id for ct in content_types]

    class _FakeActivityQS:
        def values_list(self, field, flat=False):
            return self

        def distinct(self):
            return ct_ids

    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(
            objects=SimpleNamespace(filter=lambda **kwargs: _FakeActivityQS())
        ),
    )
    monkeypatch.setattr(
        log_module,
        "ContentType",
        SimpleNamespace(
            objects=SimpleNamespace(filter=lambda id__in: list(content_types))
        ),
    )
    monkeypatch.setattr(log_module, "content_type_label", lambda ct: ct.name)

def test_V2_263_BB_01(monkeypatch):
    called = False

    def fail_filter(**kwargs):
        nonlocal called
        called = True
        raise AssertionError("Should not query ActivityLog when event is None")

    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(objects=SimpleNamespace(filter=fail_filter)),
    )
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=None))
    assert result == []
    assert called is False

def test_V2_263_BB_02(monkeypatch):
    _stub_orm(monkeypatch, [])
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=SimpleNamespace(pk=1)))
    assert result == []

def test_V2_263_BB_03(monkeypatch):
    _stub_orm(
        monkeypatch,
        [SimpleNamespace(id=2, name="Track"), SimpleNamespace(id=1, name="Event")],
    )
    result = ObjectTypeFilter.get_choices(SimpleNamespace(event=SimpleNamespace(pk=1)))
    assert result == [
        FilterChoice(value="1", label="Event"),
        FilterChoice(value="2", label="Track"),
    ]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_263_BB_04(monkeypatch):
    _stub_orm(monkeypatch, [])
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == []

def test_V2_263_BB_05(monkeypatch):
    _stub_orm(monkeypatch, [SimpleNamespace(id=10, name="Room")])
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == [
        FilterChoice(value="10", label="Room")
    ]

def test_V2_263_BB_06(monkeypatch):
    _stub_orm(
        monkeypatch,
        [SimpleNamespace(id=5, name="Zeta"), SimpleNamespace(id=3, name="Alpha")],
    )
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=object())) == [
        FilterChoice(value="3", label="Alpha"),
        FilterChoice(value="5", label="Zeta"),
    ]
```
