# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-316` (`SpeakerTable.get_visible_submissions`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_316_SpeakerTable_get_visible_submissions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số dòng hiển thị trên trang (self.paginated_rows) | Số lượng phần tử (bước nhảy 1) | 5 dòng | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bản ghi diễn giả (record).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bản ghi diễn giả (record) | P1: đã có sẵn danh sách bài nộp hiển thị (trả về trực tiếp); P2: chưa có danh sách và nằm trong trang hiện tại (nạp trước rồi trả về) | P3: chưa có danh sách và không nằm trong trang hiện tại (ném AttributeError) |
| Số dòng hiển thị trên trang (self.paginated_rows) | P1: có từ 1 dòng trở lên chứa bản ghi | P2: danh sách rỗng khi bản ghi chưa có danh sách (ném AttributeError) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-316-BB-01` | Phân hoạch | record: P1 | record.visible_submissions = [sub1]; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Trả về [sub1], không gọi prefetch_related_objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-02` | Phân hoạch | record: P2; self.paginated_rows: P1 | record chưa có visible_submissions; self.paginated_rows = [row(record)]; stub prefetch_related_objects gán visible_submissions = [sub1, sub2] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects đúng tham số submissions_for_user(event, user).order_by('title') và trả về [sub1, sub2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-03` | Phân hoạch | record: P3; self.paginated_rows: P2 | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-04` | Cận biên | len(self.paginated_rows) = 0 (min-1 cho tập chứa record) | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-05` | Biên | len(self.paginated_rows) = 1 (min chứa record) | record chưa có visible_submissions; self.paginated_rows = [row(record)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 1 phần tử [record] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-06` | Cận biên | len(self.paginated_rows) = 2 (min+1) | record chưa có visible_submissions; self.paginated_rows = [row(record), row(other)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 2 phần tử [record, other] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_316_SpeakerTable_get_visible_submissions.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_316_SpeakerTable_get_visible_submissions.py
"""V2-316 (SpeakerTable.get_visible_submissions) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.paginated_rows
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.tables import speaker as speaker_module
from pretalx.orga.tables.speaker import SpeakerTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_v2_316_bb_01_record_already_has_visible_submissions(monkeypatch):
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    sub1 = SimpleNamespace(title="Talk A")
    record = SimpleNamespace(visible_submissions=[sub1])
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == [sub1]
    prefetch_mock.assert_not_called()

def test_v2_316_bb_02_record_without_visible_submissions_triggers_prefetch(monkeypatch):
    sub1 = SimpleNamespace(title="Talk A")
    sub2 = SimpleNamespace(title="Talk B")
    ordered_qs = MagicMock(name="ordered_qs")
    base_qs = MagicMock()
    base_qs.order_by.return_value = ordered_qs
    submissions_for_user_mock = MagicMock(return_value=base_qs)
    prefetch_obj = object()
    prefetch_cls_mock = MagicMock(return_value=prefetch_obj)

    called = {}

    def fake_prefetch_related_objects(objects, *lookups):
        called["objects"] = objects
        called["lookups"] = lookups
        for obj in objects:
            obj.visible_submissions = [sub1, sub2]

    monkeypatch.setattr(speaker_module, "submissions_for_user", submissions_for_user_mock)
    monkeypatch.setattr(speaker_module, "Prefetch", prefetch_cls_mock)
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch_related_objects)

    event = SimpleNamespace(slug="ev")
    user = SimpleNamespace(pk=1)
    record = SimpleNamespace()
    table = SimpleNamespace(
        event=event,
        user=user,
        paginated_rows=[SimpleNamespace(record=record)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == [sub1, sub2]
    submissions_for_user_mock.assert_called_once_with(event, user)
    base_qs.order_by.assert_called_once_with("title")
    prefetch_cls_mock.assert_called_once_with(
        "submissions",
        queryset=ordered_qs,
        to_attr="visible_submissions",
    )
    assert called["objects"] == [record]
    assert called["lookups"] == (prefetch_obj,)

def test_v2_316_bb_03_record_not_in_empty_paginated_rows_raises_attribute_error(monkeypatch):
    base_qs = MagicMock()
    base_qs.order_by.return_value = MagicMock()
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=base_qs))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=object()))
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    record = SimpleNamespace()
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    with pytest.raises(AttributeError):
        SpeakerTable.get_visible_submissions(table, record)

    assert prefetch_mock.call_args[0][0] == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _patch_dependencies(monkeypatch, prefetched_value):
    base_qs = MagicMock()
    base_qs.order_by.return_value = MagicMock()
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=base_qs))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=object()))

    captured = {}

    def fake_prefetch(objects, *lookups):
        captured["objects"] = list(objects)
        for obj in objects:
            obj.visible_submissions = prefetched_value

    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch)
    return captured

def test_v2_316_bb_04_boundary_paginated_rows_len_0(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1"])
    record = SimpleNamespace()
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    with pytest.raises(AttributeError):
        SpeakerTable.get_visible_submissions(table, record)

    assert captured["objects"] == []

def test_v2_316_bb_05_boundary_paginated_rows_len_1(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1"])
    record = SimpleNamespace()
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=record)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == ["s1"]
    assert captured["objects"] == [record]

def test_v2_316_bb_06_boundary_paginated_rows_len_2(monkeypatch):
    captured = _patch_dependencies(monkeypatch, ["s1", "s2"])
    record = SimpleNamespace(id=1)
    other = SimpleNamespace(id=2)
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=record), SimpleNamespace(record=other)],
    )

    result = SpeakerTable.get_visible_submissions(table, record)

    assert result == ["s1", "s2"]
    assert captured["objects"] == [record, other]
    assert other.visible_submissions == ["s1", "s2"]
```
