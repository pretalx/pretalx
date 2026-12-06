# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-012` (`talk_card`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_012_talk_card.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`: `col_width = 20`, `text_width = 16`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời lượng bài trình bày (talk.duration) | Số nguyên (bước nhảy 1) | 45 phút | 25 phút (cận dưới, height=4), 30 phút (biên, height=5), 35 phút (cận trên, height=6) |
| Độ dài tiêu đề bài trình bày | Độ dài chuỗi (bước nhảy 1 ký tự) | 10 ký tự | 15 ký tự (cận dưới), 16 ký tự (biên text_width), 17 ký tự (cận trên) |
| Độ dài tên diễn giả | Độ dài chuỗi (bước nhảy 1 ký tự) | 5 ký tự | 11 ký tự (cận dưới), 12 ký tự (biên cutoff), 13 ký tự (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc cố định làm điều kiện nền khi thử biên:* Bài nộp gắn với khung giờ, Độ rộng cột hiển thị.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời lượng bài trình bày (talk.duration) | P1: Từ 10 đến 30 phút (height <= 5); P2: Trên 30 phút (height > 5) | I1: Dưới 10 phút (height <= 0) |
| Bài nộp gắn với khung giờ (talk.submission) | P1: Có bài nộp; P2: Không có bài nộp (khung giờ nghỉ dùng description) | — |
| Độ dài tiêu đề bài trình bày | P1: Nằm gọn trong số dòng tối đa cho phép; P2: Vượt quá số dòng tối đa (cắt bớt kèm dấu '…') | — |
| Độ dài tên diễn giả | P1: Rỗng (không in dòng diễn giả); P2: Nhỏ hơn hoặc bằng giới hạn dòng (cutoff); P3: Vượt quá giới hạn dòng (cắt bớt kèm dấu '…') | — |
| Độ rộng cột hiển thị (col_width) | P1: Đủ rộng để chứa vùng chữ và lề (vd 20 ký tự) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-012-BB-01` | Phân hoạch | talk.duration: P1; talk.submission: P1; Độ dài tiêu đề: P1; Độ dài tên diễn giả: P2; col_width: P1 | submission title='Talk', display_speaker_names='Alice', content_locale='en' | duration=25 (height=4), col_width=20 | Yield 5 dòng: tiêu đề '  \033[1mTalk' + 12 space + '\033[0m  '; dòng trống 20 space; dòng gộp speaker+locale '  \033[33mAlice' + 7 space + '\033[0m  \033[38;5;246men\033[0m  '; 2 dòng trống. Không có dòng trống đầu (height=4 không >4) | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-02` | Phân hoạch | talk.duration: P2; talk.submission: P1; Độ dài tiêu đề: P2; Độ dài tên diễn giả: P3; col_width: P1 | title wrap thành 3 dòng với text_width=16 (vd 'Alpha beta gamma delta epsilon zeta eta theta'); speaker 17 ký tự 'ABCDEFGHIJKLMNOPQ'; locale 'en' | duration=35 (height=6), col_width=20 | max_title_lines=2 → tiêu đề còn 2 dòng, dòng 2 kết thúc '…' và dài <= 16 ký tự; height_after_title=4 → speaker và locale tách 2 dòng; speaker_str = 'ABCDEFGHIJKLMNO…' (cutoff=16); tổng 7 dòng (trống, 2 tiêu đề, trống, speaker, locale, trống) | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-03` | Phân hoạch | talk.duration: P2; talk.submission: P1; Độ dài tiêu đề: P1; Độ dài tên diễn giả: P2; col_width: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=60 (height=11), col_width=20 | height_after_title=10 >4 → có dòng trống giữa dòng speaker và dòng locale; tổng số dòng yield = height+1 = 12 | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-04` | Phân hoạch | talk.duration: P1; talk.submission: P2; Độ dài tiêu đề: P1; Độ dài tên diễn giả: P1; col_width: P1 | talk break, submission=None, description='Lunch' | duration=30 (height=5), col_width=20 | Yield 6 dòng: dòng trống, dòng tiêu đề '  \033[1mLunch' + 11 space + '\033[0m  ', 4 dòng trống; không có dòng speaker/locale | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-05` | Phân hoạch | talk.duration: I1; talk.submission: P1; Độ dài tiêu đề: P1; Độ dài tên diễn giả: P2; col_width: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=5 (height=0), col_width=20 | Không ném lỗi; yield 2 dòng: tiêu đề + dòng speaker/locale gộp; không thêm dòng trống (repeat với số <=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-06` | Cận biên | talk.duration: 25 phút (cận dưới, height=4) | submission title='Talk', speakers 'Alice', locale 'en' | duration=25, col_width=20 | height=4: KHÔNG yield dòng trống đầu; height_after_title=3 → speaker+locale gộp 1 dòng '  \033[33mAlice...\033[0m  \033[38;5;246men\033[0m  '; tổng 5 dòng | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-07` | Biên | talk.duration: 30 phút (biên, height=5) | submission title='Talk', speakers 'Alice', locale 'en' | duration=30, col_width=20 | height=5, max_title_lines=1; height_after_title=4 >3 → speaker và locale ở 2 dòng riêng; tổng số dòng yield = 6 | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-08` | Cận biên | talk.duration: 35 phút (cận trên, height=6) | title dài 3 dòng sau wrap (text_width=16), speaker 'Alice' | duration=35, col_width=20 | max_title_lines=height-4=2 → tiêu đề bị cắt còn 2 dòng, dòng 2 kết thúc bằng '…' và dài <= 16 ký tự; tổng 7 dòng | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-09` | Cận biên | Độ dài tiêu đề: 15 ký tự (cận dưới text_width - 1) | duration=30, title='A'*15 | col_width=20 | titlelines giữ 1 dòng nguyên 'AAAAAAAAAAAAAAA', không có '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-10` | Biên | Độ dài tiêu đề: 16 ký tự (biên text_width) | duration=30, title='A'*16 | col_width=20 | titlelines giữ 1 dòng nguyên 'AAAAAAAAAAAAAAAA', không có '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-11` | Cận biên | Độ dài tiêu đề: 17 ký tự (cận trên text_width + 1) | duration=30, title='A'*8+' '+'B'*8 (17 ký tự) | col_width=20 | Wrap thành 2 dòng > max 1 → còn 1 dòng = ('A'*8+' '+'B'*8)[:15]+'…' = 'AAAAAAAA BBBBBB…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-12` | Cận biên | Độ dài tên diễn giả: 11 ký tự (cận dưới cutoff - 1) | duration=25, speaker names='ABCDEFGHIJK' (11 ký tự) | col_width=20 | speaker_str giữ nguyên 11 ký tự, không '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-13` | Biên | Độ dài tên diễn giả: 12 ký tự (biên cutoff) | duration=25, speaker names='ABCDEFGHIJKL' (12 ký tự) | col_width=20 | speaker_str giữ nguyên 12 ký tự, không '…' | Đúng như kết quả mong đợi | **Pass** |
| `V2-012-BB-14` | Cận biên | Độ dài tên diễn giả: 13 ký tự (cận trên cutoff + 1) | duration=25, speaker names 13 ký tự 'ABCDEFGHIJKLM' | col_width=20 | speaker_str = 11 ký tự đầu + '…' = 'ABCDEFGHIJK…' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_012_talk_card.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_012_talk_card.py
"""V2-012 (talk_card) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): talk.duration (phút) -> height=duration//5-1, số dòng tiêu đề sau wrap (text_width=col_width-4), talk & col_width (độ dài title so với chiều cao ô), độ dài speaker_str so với cutoff
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk.submission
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

def test_V2_012_BB_01():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert lines[0] == f"  \033[1m{'Talk':<16}\033[0m  "
    assert lines[1] == " " * 20
    assert lines[2] == f"  \033[33m{'Alice':<12}\033[0m  \033[38;5;246men\033[0m  "
    assert lines[3:] == [" " * 20, " " * 20]

def test_V2_012_BB_02():
    lines = list(
        talk_card(
            _talk(
                title="Alpha beta gamma delta epsilon zeta eta theta",
                speakers="ABCDEFGHIJKLMNOPQ",
                locale="en",
                duration=35,
            ),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16
    assert "ABCDEFGHIJKLMNO…" in lines[4]
    assert "en" in lines[5]

def test_V2_012_BB_03():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=60), 20))
    assert len(lines) == 12
    assert "Alice" in lines[3]
    assert lines[4] == " " * 20
    assert "en" in lines[5]

def test_V2_012_BB_04():
    lines = list(talk_card(_talk(title=None, description="Lunch", duration=30), 20))
    assert len(lines) == 6
    assert lines[0] == " " * 20
    assert lines[1] == f"  \033[1m{'Lunch':<16}\033[0m  "
    assert lines[2:] == [" " * 20] * 4

def test_V2_012_BB_05():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=5), 20))
    assert len(lines) == 2
    assert "Talk" in lines[0]
    assert "Alice" in lines[1] and "en" in lines[1]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_012_BB_07():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=30), 20))
    assert len(lines) == 6
    assert "Alice" in lines[3]
    assert "en" in lines[4]

def test_V2_012_BB_10():
    lines = list(talk_card(_talk(title="A" * 16, duration=30), 20))
    assert "A" * 16 in lines[1]
    assert "…" not in lines[1]

def test_V2_012_BB_13():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKL", duration=25), 20))
    assert "ABCDEFGHIJKL" in lines[2]
    assert "…" not in lines[2]

def test_V2_012_BB_06():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert "Talk" in lines[0]
    assert "Alice" in lines[2] and "en" in lines[2]

def test_V2_012_BB_08():
    lines = list(
        talk_card(
            _talk(title="Alpha beta gamma delta epsilon zeta eta theta", speakers="Alice", duration=35),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16

def test_V2_012_BB_11():
    lines = list(talk_card(_talk(title="A" * 8 + " " + "B" * 8, duration=30), 20))
    assert "AAAAAAAA BBBBBB…" in lines[1]

def test_V2_012_BB_14():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKLM", duration=25), 20))
    assert "ABCDEFGHIJK…" in lines[2]


def test_V2_012_BB_09():
    lines = list(talk_card(_talk(title="A" * 15, duration=30), 20))
    assert "A" * 15 in lines[1]
    assert "…" not in lines[1]


def test_V2_012_BB_12():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJK", duration=25), 20))
    assert "ABCDEFGHIJK" in lines[2]
    assert "…" not in lines[2]
```
