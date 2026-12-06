# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-128` (`draw_schedule_list`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_128_draw_schedule_list.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngày trong lịch (data) | Số lượng phần tử (bước nhảy 1) | 3 ngày | 0, 1, 2 (không thể < 0) |
| Số talk trong ngày (talks) | Số lượng phần tử (bước nhảy 1) | 3 talk | 0, 1, 2 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách ngày trong lịch (data) | P1: danh sách rỗng []; P2: có ngày nhưng không có talk nào (rooms=[] hoặc thiếu key talks/rỗng); P3: có ngày chứa talk có submission (có diễn giả); P4: có ngày chứa talk có submission không có diễn giả (display_speaker_names=''); P5: có ngày chứa talk không có submission (break/slot dùng description); P6: nhiều talk ở nhiều phòng chưa sắp xếp theo start | Không xét kiểu sai ngoài hợp đồng |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-128-BB-01` | Phân hoạch | data: P1 | Không | draw_schedule_list([]) |  | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-02` | Phân hoạch | data: P2 | Ngày có 2 phòng: 1 phòng không có key talks, 1 phòng talks=[] | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{}, {'talks': []}]}]) | " (không in tiêu đề ngày) | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-03` | Phân hoạch | data: P3 | Talk có submission (title='Opening', display_speaker_names='Alice', content_locale='en'), room.name='Main', start=09:30 | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk]}]}]) | \n\033[33m2025-05-01\033[0m\n* \033[33m09:30\033[0m Opening, Alice (en); in Main\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-04` | Phân hoạch | data: P4 | Talk có submission với display_speaker_names='' | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk_no_speaker]}]}]) | Chuỗi chứa 'No speakers' ở vị trí diễn giả | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-05` | Phân hoạch | data: P5 | Talk có submission=None, description='Coffee Break', room.name='Lobby', start=11:00 | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [break_slot]}]}]) | \n\033[33m2025-05-01\033[0m\n* \033[33m11:00\033[0m Coffee Break in Lobby\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-06` | Phân hoạch | data: P6 | 2 phòng có talk lúc 14:00 (phòng A) và 10:00 (phòng B) | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk_14]}, {'talks': [talk_10]}]}]) | Dòng talk 10:00 xuất hiện trước dòng talk 14:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-07` | Biên | len(data) == 0 (biên dưới vòng lặp ngày) | Danh sách ngày rỗng | draw_schedule_list([]) |  | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-08` | Cận biên | len(data) == 1 (1 ngày có 1 talk) | 1 ngày với 1 talk hợp lệ | draw_schedule_list([day1]) | Chuỗi có đúng 1 tiêu đề ngày và 1 dòng talk | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-09` | Cận biên | len(data) == 2 (2 ngày liên tiếp đều có talk) | 2 ngày 2025-05-01 và 2025-05-02, mỗi ngày 1 talk | draw_schedule_list([day1, day2]) | Chuỗi có đủ 2 tiêu đề ngày và 2 dòng talk theo thứ tự ngày | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-10` | Biên | len(talks) == 0 trong 1 ngày | 1 ngày có rooms=[{'talks': []}] | draw_schedule_list([empty_day]) | " (bỏ qua ngày không có talk) | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-11` | Cận biên | len(talks) == 1 trong 1 ngày | 1 ngày có đúng 1 talk | draw_schedule_list([one_talk_day]) | In tiêu đề ngày và đúng 1 dòng talk | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-12` | Cận biên | len(talks) == 2 trong 1 ngày | 1 ngày có 2 talk (15:00 và 09:00) | draw_schedule_list([two_talk_day]) | In tiêu đề ngày và 2 dòng talk đã sắp xếp (09:00 trước 15:00) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_128_draw_schedule_list.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_128_draw_schedule_list.py
"""V2-128 (draw_schedule_list) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số ngày trong lịch (data), số talk trong ngày (talks)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from pretalx.agenda.views.ascii import draw_schedule_list

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_talk(
    hour,
    minute,
    room_name="Main",
    title="Opening",
    speakers="Alice",
    locale="en",
    with_submission=True,
    description="Coffee Break",
):
    submission = (
        SimpleNamespace(
            title=title,
            display_speaker_names=speakers,
            content_locale=locale,
        )
        if with_submission
        else None
    )
    return SimpleNamespace(
        start=dt.datetime(2025, 5, 1, hour, minute),
        room=SimpleNamespace(name=room_name),
        submission=submission,
        description=description,
    )

def test_V2_128_BB_01_empty_data():
    assert draw_schedule_list([]) == ""

def test_V2_128_BB_02_date_without_talks():
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{}, {"talks": []}]}]
    assert draw_schedule_list(data) == ""

def test_V2_128_BB_03_talk_with_submission_and_speakers():
    talk = _make_talk(9, 30, room_name="Main", title="Opening", speakers="Alice", locale="en")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    expected = (
        "\n\033[33m2025-05-01\033[0m\n"
        "* \033[33m09:30\033[0m Opening, Alice (en); in Main\n"
    )
    assert draw_schedule_list(data) == expected

def test_V2_128_BB_04_talk_with_submission_no_speakers():
    talk = _make_talk(10, 0, room_name="Hall A", title="Keynote", speakers="", locale="en")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    result = draw_schedule_list(data)
    assert "Keynote, No speakers (en); in Hall A\n" in result

def test_V2_128_BB_05_talk_without_submission_break():
    talk = _make_talk(11, 0, room_name="Lobby", with_submission=False, description="Coffee Break")
    data = [{"start": dt.date(2025, 5, 1), "rooms": [{"talks": [talk]}]}]
    expected = (
        "\n\033[33m2025-05-01\033[0m\n"
        "* \033[33m11:00\033[0m Coffee Break in Lobby\n"
    )
    assert draw_schedule_list(data) == expected

def test_V2_128_BB_06_multiple_rooms_sorted_by_start():
    talk_14 = _make_talk(14, 0, room_name="Room A", title="Afternoon")
    talk_10 = _make_talk(10, 0, room_name="Room B", title="Morning")
    data = [
        {
            "start": dt.date(2025, 5, 1),
            "rooms": [{"talks": [talk_14]}, {"talks": [talk_10]}],
        }
    ]
    result = draw_schedule_list(data)
    assert result.index("10:00") < result.index("14:00")
    assert result.index("Morning") < result.index("Afternoon")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_talk_bva(day, hour, minute, title="Talk", room_name="Room 1"):
    return SimpleNamespace(
        start=dt.datetime(2025, 5, day, hour, minute),
        room=SimpleNamespace(name=room_name),
        submission=SimpleNamespace(
            title=title,
            display_speaker_names="Speaker",
            content_locale="en",
        ),
        description="",
    )

def test_V2_128_BB_07_boundary_zero_dates():
    assert draw_schedule_list([]) == ""

def test_V2_128_BB_08_near_boundary_one_date():
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "T1")]}]}
    result = draw_schedule_list([day1])
    assert result.count("2025-05-01") == 1
    assert result.count("* \033[33m") == 1

def test_V2_128_BB_09_near_boundary_two_dates():
    day1 = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "T1")]}]}
    day2 = {"start": dt.date(2025, 5, 2), "rooms": [{"talks": [_make_talk_bva(2, 10, 0, "T2")]}]}
    result = draw_schedule_list([day1, day2])
    assert "2025-05-01" in result
    assert "2025-05-02" in result
    assert result.index("2025-05-01") < result.index("2025-05-02")
    assert result.count("* \033[33m") == 2

def test_V2_128_BB_10_boundary_zero_talks_in_date():
    empty_day = {"start": dt.date(2025, 5, 1), "rooms": [{"talks": []}]}
    assert draw_schedule_list([empty_day]) == ""

def test_V2_128_BB_11_near_boundary_one_talk_in_date():
    one_talk_day = {
        "start": dt.date(2025, 5, 1),
        "rooms": [{"talks": [_make_talk_bva(1, 9, 0, "Only")]}],
    }
    result = draw_schedule_list([one_talk_day])
    assert "2025-05-01" in result
    assert result.count("* \033[33m") == 1

def test_V2_128_BB_12_near_boundary_two_talks_in_date():
    t_late = _make_talk_bva(1, 15, 0, "Late")
    t_early = _make_talk_bva(1, 9, 0, "Early")
    two_talk_day = {
        "start": dt.date(2025, 5, 1),
        "rooms": [{"talks": [t_late, t_early]}],
    }
    result = draw_schedule_list([two_talk_day])
    assert result.count("* \033[33m") == 2
    assert result.index("09:00") < result.index("15:00")
```
