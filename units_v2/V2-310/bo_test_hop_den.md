# Bộ kiểm thử Hộp đen hợp nhất — V2-310 (`add_html_below_session_pages`)

- **File nguồn:** `src/pretalx/orga/receivers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_310_add_html_below_session_pages.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `display_settings['texts']['agenda_session_below']` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài: 0, 1, nom.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `display_settings['texts']['agenda_session_below']` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chuỗi khác rỗng -> rich_text(text) | P2: thiếu khóa 'texts' hoặc 'agenda_session_below'; P3: chuỗi rỗng; P4: texts=None | độ dài: 0, 1, nom |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U360-BB-01` | Phân hoạch | display_settings['texts']['agenda_session_below']: P1 | event.display_settings={'texts':{'agenda_session_below':'**Hi**'}} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về HTML rich_text chứa '<strong>Hi</strong>' | Đúng như kết quả mong đợi | **Pass** |
| `U360-BB-02` | Phân hoạch | display_settings['texts']['agenda_session_below']: P2 | display_settings={} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U360-BB-03` | Phân hoạch | display_settings['texts']['agenda_session_below']: P3 | texts={'agenda_session_below':''} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U360-BB-04` | Phân hoạch | display_settings['texts']['agenda_session_below']: P4 | display_settings={'texts': None} | add_html_below_session_pages(sender=event, request=req, submission=s) | Mong đợi trả về ''; thực tế AttributeError 'NoneType' object has no attribute 'get' [NGHI LỖI: không xử lý texts=None] | XFAIL (NGHI LỖI: không xử lý texts=None (AttributeError)) | **XFAIL** |
| `U360-BB-05` | Biên | độ dài: 1 | texts={'agenda_session_below':'a'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('a') (vd '<p>a</p>'), khác '' | Đúng như kết quả mong đợi | **Pass** |
| `U360-BB-06` | Cận biên | độ dài: 2 | texts={'agenda_session_below':'ab'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('ab') (vd '<p>ab</p>') | Đúng như kết quả mong đợi | **Pass** |
