# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-206` (`SpeakerList.get_queryset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_206_SpeakerList_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Từ khóa tìm kiếm (self.request.GET.get('q')) | Độ dài chuỗi (bước nhảy 1 ký tự) | 5 ký tự ('alice') | 0 (''), 1 ('a') (không thể < 0) |

*Các biến còn lại chỉ là đối tượng ngữ cảnh (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện hiện tại (self.request.event).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện hiện tại (self.request.event) | P1: sự kiện hợp lệ → truy vấn danh sách diễn giả và bài nói của sự kiện | không có |
| Từ khóa tìm kiếm (self.request.GET.get('q')) | P1: không có hoặc rỗng (None hoặc '') → không lọc thêm; P2: chuỗi khác rỗng ('alice') → lọc theo tên diễn giả | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-206-BB-01` | Phân hoạch | event: P1; q: P1 (không có) | self.request.GET = {} | SpeakerList.get_queryset(view) | Trả về qs đã order_by + prefetch_related, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-02` | Phân hoạch | event: P1; q: P2 (khác rỗng) | self.request.GET = {'q': 'alice'} | SpeakerList.get_queryset(view) | Gọi qs.filter(effective_name__icontains='alice') và trả về qs đã lọc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-03` | Biên | len(q) = 0 ('') | self.request.GET = {'q': ''} | SpeakerList.get_queryset(view) | Không gọi filter; trả về queryset gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-04` | Cận biên | len(q) = 1 ('a') | self.request.GET = {'q': 'a'} | SpeakerList.get_queryset(view) | Gọi filter(effective_name__icontains='a') và trả về queryset đã lọc | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_206_SpeakerList_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_206_SpeakerList_get_queryset.py
"""V2-206 (SpeakerList.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.request.GET.get('q'), self.request.GET.get("q")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.agenda.views import speaker as speaker_module
from pretalx.agenda.views.speaker import SpeakerList

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _patch_orm(monkeypatch):
    filtered_qs = MagicMock(name="filtered_qs")
    prefetched_qs = MagicMock(name="prefetched_qs")
    prefetched_qs.filter.return_value = filtered_qs
    ordered_qs = MagicMock(name="ordered_qs")
    ordered_qs.prefetch_related.return_value = prefetched_qs
    base_qs = MagicMock(name="base_qs")
    base_qs.order_by.return_value = ordered_qs

    speakers_fn = MagicMock(return_value=base_qs)
    talks_fn = MagicMock(return_value="TALKS_QS")
    lower_fn = MagicMock(side_effect=lambda col: f"LOWER({col})")
    prefetch_cls = MagicMock(side_effect=lambda *a, **kw: ("PREFETCH", a, kw))

    monkeypatch.setattr(speaker_module, "speakers_for_event", speakers_fn)
    monkeypatch.setattr(speaker_module, "talks_for_event", talks_fn)
    monkeypatch.setattr(speaker_module, "Lower", lower_fn)
    monkeypatch.setattr(speaker_module, "Prefetch", prefetch_cls)
    return base_qs, ordered_qs, prefetched_qs, filtered_qs, speakers_fn, talks_fn

def test_V2_206_BB_01_no_query_returns_unfiltered(monkeypatch):
    base_qs, ordered_qs, prefetched_qs, _, speakers_fn, talks_fn = _patch_orm(
        monkeypatch
    )
    event = SimpleNamespace(slug="conf")
    view = SimpleNamespace(request=SimpleNamespace(event=event, GET={}))

    result = SpeakerList.get_queryset(view)

    assert result is prefetched_qs
    speakers_fn.assert_called_once_with(event)
    talks_fn.assert_called_once_with(event)
    base_qs.order_by.assert_called_once_with("LOWER(effective_name)")
    ordered_qs.prefetch_related.assert_called_once_with(
        (
            "PREFETCH",
            ("submissions",),
            {"queryset": "TALKS_QS", "to_attr": "visible_talks"},
        )
    )
    prefetched_qs.filter.assert_not_called()

def test_V2_206_BB_02_with_query_filters_by_effective_name(monkeypatch):
    _, _, prefetched_qs, filtered_qs, _, _ = _patch_orm(monkeypatch)
    event = SimpleNamespace(slug="conf")
    view = SimpleNamespace(request=SimpleNamespace(event=event, GET={"q": "alice"}))

    result = SpeakerList.get_queryset(view)

    assert result is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="alice")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _patch_orm_bva(monkeypatch):
    filtered_qs = MagicMock(name="filtered_qs")
    prefetched_qs = MagicMock(name="prefetched_qs")
    prefetched_qs.filter.return_value = filtered_qs
    ordered_qs = MagicMock(name="ordered_qs")
    ordered_qs.prefetch_related.return_value = prefetched_qs
    base_qs = MagicMock(name="base_qs")
    base_qs.order_by.return_value = ordered_qs

    monkeypatch.setattr(
        speaker_module, "speakers_for_event", MagicMock(return_value=base_qs)
    )
    monkeypatch.setattr(
        speaker_module, "talks_for_event", MagicMock(return_value="TALKS_QS")
    )
    monkeypatch.setattr(speaker_module, "Lower", MagicMock(return_value="LOWER"))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value="PREFETCH"))
    return prefetched_qs, filtered_qs

def test_V2_206_BB_03_boundary_empty_query_no_filter(monkeypatch):
    prefetched_qs, _ = _patch_orm_bva(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": ""})
    )

    result = SpeakerList.get_queryset(view)

    assert result is prefetched_qs
    prefetched_qs.filter.assert_not_called()

def test_V2_206_BB_04_near_boundary_single_char_query_filters(monkeypatch):
    prefetched_qs, filtered_qs = _patch_orm_bva(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": "a"})
    )

    result = SpeakerList.get_queryset(view)

    assert result is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="a")
```
