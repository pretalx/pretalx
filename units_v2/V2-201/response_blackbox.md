# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-201` (`event_speaker_urls`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/html_export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_201_event_speaker_urls.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng diễn giả (event.speakers) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | 0, 1 (không thể < 0); lặp 2 diễn giả |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách diễn giả (event.speakers) | P1: danh sách rỗng [] → không phát sinh URL; P2: danh sách có ≥ 1 diễn giả đủ urls.public và urls.talks_ical → phát sinh 2 URL mỗi diễn giả | P3: None (không lặp được) → ném TypeError; P4: diễn giả thiếu thuộc tính urls → ném AttributeError |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-201-BB-01` | Phân hoạch | event.speakers: P1 | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-02` | Phân hoạch | event.speakers: P2 | event.speakers có 2 speaker hợp lệ | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-03` | Phân hoạch | event.speakers: P3 (Invalid) | event.speakers = None | list(event_speaker_urls(event)) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-04` | Phân hoạch | event.speakers: P4 (Invalid) | speaker thiếu thuộc tính urls | list(event_speaker_urls(event)) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-05` | Biên | len(event.speakers) = 0 (min) | event.speakers = [] | list(event_speaker_urls(event)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-06` | Cận biên | len(event.speakers) = 1 (min+1) | event.speakers gồm 1 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical] | Đúng như kết quả mong đợi | **Pass** |
| `V2-201-BB-07` | Cận biên | len(event.speakers) = 2 (lặp nhiều lần) | event.speakers gồm 2 speaker | list(event_speaker_urls(event)) | [s1.public, s1.ical, s2.public, s2.ical] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_201_event_speaker_urls.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_201_event_speaker_urls.py
"""V2-201 (event_speaker_urls) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.speakers
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.agenda.html_export import event_speaker_urls

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_speaker(code):
    return SimpleNamespace(
        urls=SimpleNamespace(
            public=f"/event/speaker/{code}/",
            talks_ical=f"/event/speaker/{code}/talks.ics",
        )
    )

def test_V2_201_BB_01_empty_speakers():
    event = SimpleNamespace(speakers=[])
    assert list(event_speaker_urls(event)) == []

def test_V2_201_BB_02_multiple_speakers():
    event = SimpleNamespace(speakers=[_make_speaker("A"), _make_speaker("B")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/A/",
        "/event/speaker/A/talks.ics",
        "/event/speaker/B/",
        "/event/speaker/B/talks.ics",
    ]

def test_V2_201_BB_03_non_iterable_speakers_raises():
    event = SimpleNamespace(speakers=None)
    with pytest.raises(TypeError):
        list(event_speaker_urls(event))

def test_V2_201_BB_04_speaker_missing_urls_raises():
    event = SimpleNamespace(speakers=[SimpleNamespace()])
    with pytest.raises(AttributeError):
        list(event_speaker_urls(event))

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_201_BB_05_boundary_zero_speakers():
    event = SimpleNamespace(speakers=[])
    assert list(event_speaker_urls(event)) == []

def test_V2_201_BB_06_near_boundary_one_speaker():
    event = SimpleNamespace(speakers=[_make_speaker("S1")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/S1/",
        "/event/speaker/S1/talks.ics",
    ]

def test_V2_201_BB_07_near_boundary_two_speakers():
    event = SimpleNamespace(speakers=[_make_speaker("S1"), _make_speaker("S2")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/S1/",
        "/event/speaker/S1/talks.ics",
        "/event/speaker/S2/",
        "/event/speaker/S2/talks.ics",
    ]
```
