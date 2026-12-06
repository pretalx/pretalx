# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-068` (`get_line_parts`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến trạng thái rời rạc (có slot / `None` và ký tự lấp đầy), không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bài bắt đầu phòng trái (start1) | P1: có slot (khác None); P2: None | — |
| Bài bắt đầu phòng phải (start2) | P1: có slot (khác None); P2: None | — |
| Bài kết thúc phòng trái (end1) | P1: có slot (khác None); P2: None | — |
| Bài kết thúc phòng phải (end2) | P1: có slot (khác None); P2: None | — |
| Bài đang chạy phòng trái (run1) | P1: có slot (khác None); P2: None | — |
| Bài đang chạy phòng phải (run2) | P1: có slot (khác None); P2: None | — |
| Ký tự lấp đầy (fill_char) | P1: '-' (gạch ngang); P2: ' ' (khoảng trắng) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-068-BB-01` | Phân hoạch | run1: P1; start2: P1 (ưu tiên nhánh '├') | - | start2='t', run1='t', các tham số khác None, fill_char='-' | Trả về ['├'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-02` | Phân hoạch | run2: P1; end1: P1 (ưu tiên nhánh '┤') | - | end1='t', run2='t', các tham số khác None, fill_char='-' | Trả về ['┤'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-03` | Phân hoạch | start1: P1; start2: P1; run1 và run2: P2 | - | start1='t', start2='t', các tham số khác None, fill_char='-' | Trả về ['┬'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-04` | Phân hoạch | run1: P1; start1/start2/end1/end2: P2 | - | run1='t', các tham số khác None, fill_char='-' | Trả về ['│'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-05` | Phân hoạch | start1..run2: P2; fill_char: P2 | - | tất cả None, fill_char=' ' | Trả về [' '] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-06` | Phân hoạch | start1: P1; các tham số khác: P2 | - | start1='t', các tham số khác None, fill_char='-' | Trả về ['┐'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-07` | Phân hoạch | start1/start2/end1/end2: P1; run1/run2: P2 | - | start1='t', start2='t', end1='t', end2='t', run1=run2=None, fill_char='-' | Trả về ['┼'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-08` | Phân hoạch | end1: P1; end2: P1; các tham số khác: P2 | - | end1='t', end2='t', các tham số khác None, fill_char='-' | Trả về ['┴'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-09` | Phân hoạch | start1/start2/end2: P1; end1/run1/run2: P2 | - | start1='t', start2='t', end2='t', end1=run1=run2=None, fill_char='-' | Trả về ['┼'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py
"""V2-068 (get_line_parts) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương: start1, start2, end1, end2, run1, run2, fill_char
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.agenda.views.ascii import (
    draw_ascii_schedule,
    draw_dt_line,
    draw_grid_for_day,
    get_line_parts,
    talk_card,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _talk(pk=1, title="Talk", speakers="Alice", locale="en", duration=30, start=None, end=None, room="A", description=""):
    sub = SimpleNamespace(title=title, display_speaker_names=speakers, content_locale=locale) if title is not None else None
    return SimpleNamespace(
        pk=pk,
        submission=sub,
        description=description,
        duration=duration,
        start=start,
        local_end=end,
        room=SimpleNamespace(name=room),
    )

@pytest.mark.parametrize('kwargs, expected', [(dict(start1=None, start2='t', end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['├']), (dict(start1=None, start2=None, end1='t', end2=None, run1=None, run2='t', fill_char='-'), ['┤']), (dict(start1='t', start2='t', end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┬']), (dict(start1=None, start2=None, end1=None, end2=None, run1='t', run2=None, fill_char='-'), ['│']), (dict(start1=None, start2=None, end1=None, end2=None, run1=None, run2=None, fill_char=' '), [' '])], ids=['V2-068-BB-01', 'V2-068-BB-02', 'V2-068-BB-03', 'V2-068-BB-04', 'V2-068-BB-05'])
def test_get_line_parts(kwargs, expected):
    assert get_line_parts(**kwargs) == expected

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('kwargs, expected', [(dict(start1='t', start2=None, end1=None, end2=None, run1=None, run2=None, fill_char='-'), ['┐']), (dict(start1='t', start2='t', end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┼']), (dict(start1=None, start2=None, end1='t', end2='t', run1=None, run2=None, fill_char='-'), ['┴']), (dict(start1='t', start2='t', end1=None, end2='t', run1=None, run2=None, fill_char='-'), ['┼'])], ids=['V2-068-BB-06', 'V2-068-BB-07', 'V2-068-BB-08', 'V2-068-BB-09'])
def test_get_line_parts_bva(kwargs, expected):
    assert get_line_parts(**kwargs) == expected
```
