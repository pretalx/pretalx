# U360 · `add_html_below_session_pages` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U360_add_html_below_session_pages.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `display_settings['texts']['agenda_session_below']`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`display_settings['texts']['agenda_session_below']`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| display_settings['texts']['agenda_session_below'] | P1: chuỗi khác rỗng -> rich_text(text) | P2: thiếu khóa 'texts' hoặc 'agenda_session_below'; P3: chuỗi rỗng; P4: texts=None | độ dài: 0, 1, nom |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U360-BB-01 | display_settings['texts']['agenda_session_below']: P1 | event.display_settings={'texts':{'agenda_session_below':'**Hi**'}} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về HTML rich_text chứa '<strong>Hi</strong>' | Đúng như kết quả mong đợi | Pass |
| U360-BB-02 | display_settings['texts']['agenda_session_below']: P2 | display_settings={} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U360-BB-03 | display_settings['texts']['agenda_session_below']: P3 | texts={'agenda_session_below':''} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U360-BB-04 | display_settings['texts']['agenda_session_below']: P4 | display_settings={'texts': None} | add_html_below_session_pages(sender=event, request=req, submission=s) | Mong đợi trả về ''; thực tế AttributeError 'NoneType' object has no attribute 'get' [NGHI LỖI: không xử lý texts=None] | XFAIL (NGHI LỖI: không xử lý texts=None (AttributeError)) | XFAIL |
