# Kiểm thử Hộp đen hợp nhất — V2-012 (`talk_card`)

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_012_talk_card.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Talk.duration (phút) -> height=duration//5-1 | float / Decimal (2 chữ số thập phân) (ε = 0.01) | mức bình thường giữa vùng hợp lệ | duration: 5, 10, 30, 35, 60 (mốc height=5 ⇔ duration 30: 25/30/35) |
| Số dòng tiêu đề sau wrap (text_width=col_width-4) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | len title = text_width, text_width+1 (1 dòng / 2 dòng) với max_title_lines=1 |
| Talk & col_width (độ dài title so với chiều cao ô) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 2, 3, 4, 5 |
| Độ dài speaker_str so với cutoff | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | cutoff-1, cutoff, cutoff+1 (cutoff=12 khi gộp, 16 khi tách với col_width=20) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Talk.submission.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Talk.duration (phút) -> height=duration//5-1 | P1: duration<=30 (height<=5, max_title_lines=1); P2: duration>30 (height>5, max_title_lines=height-4) | P3: duration<10 (height<=0) |
| Talk.submission | P1: có submission; P2: None (break, dùng description) | — |
| Số dòng tiêu đề sau wrap (text_width=col_width-4) | P1: <= max_title_lines; P2: > max_title_lines (cắt, thêm '…') | — |
| Talk & col_width (độ dài title so với chiều cao ô) | P1: <=3 (gộp speaker+locale 1 dòng); P2: >3 (tách dòng); P3: >4 (thêm dòng trống) | — |
| Độ dài speaker_str so với cutoff | P1: <= cutoff; P2: > cutoff (cắt + '…'); P3: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U039-BB-01` | Phân hoạch | talk.duration (phút) -> height=duration//5-1: P1; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P1; độ dài speaker_str so với cutoff: P1 | submission title='Talk', display_speaker_names='Alice', content_locale='en' | duration=25 (height=4), col_width=20 | Yield 5 dòng: tiêu đề '  \033[1mTalk' + 12 space + '\033[0m  '; dòng trống 20 space; dòng gộp speaker+locale '  \033[33mAlice' + 7 space + '\033[0m  \033[38;5;246men\033[0m  '; 2 dòng trống. Không có dòng trống đầu (height=4 không >4) | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-02` | Phân hoạch | talk.duration (phút) -> height=duration//5-1: P2; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P2; height_after_title: P2; độ dài speaker_str so với cutoff: P2 | title wrap thành 3 dòng với text_width=16 (vd 'Alpha beta gamma delta epsilon zeta eta theta'); speaker 17 ký tự 'ABCDEFGHIJKLMNOPQ'; locale 'en' | duration=35 (height=6), col_width=20 | max_title_lines=2 → tiêu đề còn 2 dòng, dòng 2 kết thúc '…' và dài <= 16 ký tự; height_after_title=4 → speaker và locale tách 2 dòng; speaker_str = 'ABCDEFGHIJKLMNO…' (cutoff=16); tổng 7 dòng (trống, 2 tiêu đề, trống, speaker, locale, trống) | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-03` | Phân hoạch | talk.duration (phút) -> height=duration//5-1: P2; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P3; độ dài speaker_str so với cutoff: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=60 (height=11), col_width=20 | height_after_title=10 >4 → có dòng trống giữa dòng speaker và dòng locale; tổng số dòng yield = height+1 = 12 | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-04` | Phân hoạch | talk.duration (phút) -> height=duration//5-1: P1; talk.submission: P2; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; height_after_title: P2; độ dài speaker_str so với cutoff: P3 | talk break, submission=None, description='Lunch' | duration=30 (height=5), col_width=20 | Yield 6 dòng: dòng trống, dòng tiêu đề '  \033[1mLunch' + 11 space + '\033[0m  ', 4 dòng trống; không có dòng speaker/locale | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-05` | Phân hoạch | talk.duration (phút) -> height=duration//5-1: P3; talk.submission: P1; số dòng tiêu đề sau wrap (text_width=col_width-4): P1; độ dài speaker_str so với cutoff: P1 | submission title='Talk', speaker 'Alice', locale 'en' | duration=5 (height=0), col_width=20 | Không ném lỗi; yield 2 dòng: tiêu đề + dòng speaker/locale gộp; không thêm dòng trống (repeat với số <=0) | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-06` | Biên | talk.duration (phút) -> height=duration//5-1: P1 (biên height=5 (duration=30)) | submission title='Talk', speakers 'Alice', locale 'en' | duration=30, col_width=20 | height=5, max_title_lines=1; height_after_title=4 >3 → speaker và locale ở 2 dòng riêng; tổng số dòng yield = 6 | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-07` | Biên | số dòng tiêu đề sau wrap (text_width=col_width-4): P1 (biên len title=text_width=16) | duration=30, title='A'*16 | col_width=20 | titlelines giữ 1 dòng nguyên 'AAAAAAAAAAAAAAAA', không có '…' | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-08` | Biên | độ dài speaker_str so với cutoff: P1 (biên len speaker=cutoff=12 (gộp)) | duration=25, speaker names='ABCDEFGHIJKL' (12) | col_width=20 | speaker_str giữ nguyên 12 ký tự, không '…' | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-09` | Cận biên | talk.duration (phút) -> height=duration//5-1: P1; height_after_title: P1 (cận biên height=4 (duration=25)) | như trên | duration=25, col_width=20 | height=4: KHÔNG yield dòng trống đầu; height_after_title=3 → speaker+locale gộp 1 dòng '  \033[33mAlice...\033[0m  \033[38;5;246men\033[0m  '; tổng 5 dòng | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-10` | Cận biên | talk.duration (phút) -> height=duration//5-1: P2 (cận biên height=6 (duration=35)) | title dài 3 dòng sau wrap (text_width=16), speaker 'Alice' | duration=35, col_width=20 | max_title_lines=height-4=2 → tiêu đề bị cắt còn 2 dòng, dòng 2 kết thúc bằng '…' và dài <= 16 ký tự; tổng 7 dòng | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-11` | Cận biên | số dòng tiêu đề sau wrap (text_width=col_width-4): P2 (cận biên len title=text_width+1=17) | duration=30, title='A'*8+' '+'B'*8 (17 ký tự) | col_width=20 | Wrap thành 2 dòng > max 1 → còn 1 dòng = ('A'*8+' '+'B'*8)[:15]+'…' = 'AAAAAAAA BBBBBB…' | Đúng như kết quả mong đợi | **Pass** |
| `U039-BB-12` | Cận biên | độ dài speaker_str so với cutoff: P2 (cận biên len speaker=cutoff+1=13) | duration=25, speaker names 13 ký tự 'ABCDEFGHIJKLM' | col_width=20 | speaker_str = 11 ký tự đầu + '…' = 'ABCDEFGHIJK…' | Đúng như kết quả mong đợi | **Pass** |
