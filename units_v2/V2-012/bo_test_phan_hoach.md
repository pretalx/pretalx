# U039 · `talk_card` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 41–108)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U039_talk_card.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `talk.duration (phút) -> height=duration//5-1`, `số dòng tiêu đề sau wrap (text_width=col_width-4)`, `talk & col_width (độ dài title so với chiều cao ô)`, `độ dài speaker_str so với cutoff`, `talk.submission`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`talk.duration (phút) -> height=duration//5-1`, `số dòng tiêu đề sau wrap (text_width=col_width-4)`, `talk & col_width (độ dài title so với chiều cao ô)`, `độ dài speaker_str so với cutoff`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| talk.duration (phút) -> height=duration//5-1 | P1: duration<=30 (height<=5, max_title_lines=1); P2: duration>30 (height>5, max_title_lines=height-4) | P3: duration<10 (height<=0) | duration: 5, 10, 30, 35, 60 (mốc height=5 ⇔ duration 30: 25/30/35) |
| talk.submission | P1: có submission; P2: None (break, dùng description) | - | không có biên số – chỉ phân hoạch |
| số dòng tiêu đề sau wrap (text_width=col_width-4) | P1: <= max_title_lines; P2: > max_title_lines (cắt, thêm '…') | - | len title = text_width, text_width+1 (1 dòng / 2 dòng) với max_title_lines=1 |
| talk & col_width (độ dài title so với chiều cao ô) | P1: <=3 (gộp speaker+locale 1 dòng); P2: >3 (tách dòng); P3: >4 (thêm dòng trống) | - | 2, 3, 4, 5 |
| độ dài speaker_str so với cutoff | P1: <= cutoff; P2: > cutoff (cắt + '…'); P3: rỗng | - | cutoff-1, cutoff, cutoff+1 (cutoff=12 khi gộp, 16 khi tách với col_width=20) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U039-BB-01 | talk.duration (phút) -> height=duration//5-1: P1; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P1; độ dài speaker_str so với cutoff: P1 | submission title='Talk', display_speaker_names='Alice', content_locale='en' | duration=25 (height=4), col_width=20 | Yield 5 dòng: tiêu đề '  \033[1mTalk' + 12 space + '\033[0m  '; dòng trống 20 space; dòng gộp speaker+locale '  \033[33mAlice' + 7 space + '\033[0m  \033[38;5;246men\033[0m  '; 2 dòng trống. Không có dòng trống đầu (height=4 không >4) | Đúng như kết quả mong đợi | Pass |
| U039-BB-02 | talk.duration (phút) -> height=duration//5-1: P2; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P2; height_after_title: P2; độ dài speaker_str so với cutoff: P2 | title wrap thành 3 dòng với text_width=16 (vd 'Alpha beta gamma delta epsilon zeta eta theta'); speaker 17 ký tự 'ABCDEFGHIJKLMNOPQ'; locale 'en' | duration=35 (height=6), col_width=20 | max_title_lines=2 → tiêu đề còn 2 dòng, dòng 2 kết thúc '…' và dài <= 16 ký tự; height_after_title=4 → speaker và locale tách 2 dòng; speaker_str = 'ABCDEFGHIJKLMNO…' (cutoff=16); tổng 7 dòng (trống, 2 tiêu đề, trống, speaker, locale, trống) | Đúng như kết quả mong đợi | Pass |
| U039-BB-03 | talk.duration (phút) -> height=duration//5-1: P2; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P3; độ dài speaker_str so với cutoff: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=60 (height=11), col_width=20 | height_after_title=10 >4 → có dòng trống giữa dòng speaker và dòng locale; tổng số dòng yield = height+1 = 12 | Đúng như kết quả mong đợi | Pass |
| U039-BB-04 | talk.duration (phút) -> height=duration//5-1: P1; talk.submission: P2; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P2; độ dài speaker_str so với cutoff: P3 | talk break, submission=None, description='Lunch' | duration=30 (height=5), col_width=20 | Yield 6 dòng: dòng trống, dòng tiêu đề '  \033[1mLunch' + 11 space + '\033[0m  ', 4 dòng trống; không có dòng speaker/locale | Đúng như kết quả mong đợi | Pass |
| U039-BB-05 | talk.duration (phút) -> height=duration//5-1: P3; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; độ dài speaker_str so với cutoff: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=5 (height=0), col_width=20 | Không ném lỗi; yield 2 dòng: tiêu đề + dòng speaker/locale gộp; không thêm dòng trống (repeat với số <=0) | Đúng như kết quả mong đợi | Pass |
