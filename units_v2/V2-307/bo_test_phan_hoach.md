# V2-307 · `MailTemplate.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/models/templates.py` (dòng 102–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_307_MailTemplate_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.text` | P1: rỗng (`""`, `None`) → bỏ qua kiểm tra liên kết; P2: khác rỗng, không có liên kết rỗng → hợp lệ | P3: khác rỗng, chứa liên kết có `href` rỗng → `ValidationError({"text": ...})` | độ dài `len(self.text)`: 0 (`""`, biên bỏ qua), 1 (`"a"`, cận biên kiểm tra) |
| `self.event_id` | P1: `None` / `0` (falsy) → bỏ qua kiểm tra liên kết; P2: ID hợp lệ (truthy) → thực hiện kiểm tra khi `self.text` khác rỗng | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-307-BB-01 | `self.text`: P1 (`""`); `self.event_id`: P2 (`1`) | `tmpl.text=""`, `tmpl.event_id=1`; stub `super().clean` và `validate_text_no_empty_links` | `tmpl.clean()` | Trả về `None`, không gọi `validate_text_no_empty_links` | Đúng như kết quả mong đợi | Pass |
| V2-307-BB-02 | `self.text`: P2 (`"Hello"`); `self.event_id`: P1 (`None`) | `tmpl.text="Hello"`, `tmpl.event_id=None` | `tmpl.clean()` | Trả về `None`, không gọi `validate_text_no_empty_links` | Đúng như kết quả mong đợi | Pass |
| V2-307-BB-03 | `self.text`: P2; `self.event_id`: P2 | `tmpl.text="Hello [site](https://example.com)"`, `tmpl.event_id=1`, `validate_text_no_empty_links` không lỗi | `tmpl.clean()` | Gọi `validate_text_no_empty_links` và trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-307-BB-04 | `self.text`: P3; `self.event_id`: P2 | `tmpl.text="Broken [link]()"`, `tmpl.event_id=1`, `validate_text_no_empty_links` ném `ValidationError("Empty link")` | `tmpl.clean()` | Ném `ValidationError` với `error_dict` có khóa `"text"` chứa `["Empty link"]` | Đúng như kết quả mong đợi | Pass |
