# Kiểm thử Hộp đen hợp nhất — V2-226 (`RequestRequire.get_help_text`)

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_226_RequestRequire_get_help_text.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Min_length | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 0, 1, 2 |
| Max_length | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Text, Count_in.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Min_length | P1: None/0; P2: >0 | — |
| Max_length | P1: None/0; P2: >0 | — |
| Text | P1: rỗng; P2: chuỗi | — |
| Count_in | P1: 'chars'; P2: 'words' | P3: giá trị khác (KeyError) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U182-BB-01` | Phân hoạch | min_length: P1; max_length: P1; text: P2; count_in: P1 | - | get_help_text('Hi', None, None, 'chars') | Trả về 'Hi' nguyên văn | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-02` | Phân hoạch | min_length: P2; max_length: P2; text: P2; count_in: P1 | - | get_help_text('Intro', 10, 20, 'chars') | 'Intro Please write between 10 and 20 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-03` | Phân hoạch | min_length: P1; max_length: P2; text: P1; count_in: P2 | - | get_help_text('', None, 50, 'words') | 'Please write at most 50 words.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-04` | Phân hoạch | min_length: P2; max_length: P2; count_in: P3 | - | get_help_text('', 1, 2, 'lines') | Mong đợi ValueError có thông báo rõ [NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp] | XFAIL (NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp) | **XFAIL** |
| `U182-BB-05` | Biên | min_length: P1; max_length: P1 (biên min=0, max=0) | - | get_help_text('', 0, 0) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-06` | Cận biên | min_length: P2; max_length: P1 (cận biên min=1) | - | get_help_text('', 1, None, 'chars') | 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `U182-BB-07` | Cận biên | max_length: P2 (cận biên max=1) | - | get_help_text('', None, 1, 'chars') | 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
