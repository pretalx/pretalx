# Bộ kiểm thử Hộp đen hợp nhất — V2-305 (`WriteSessionMailForm.__init__`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_305_WriteSessionMailForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.locales` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(event.locales)`: 0 (dưới biên), 1 (biên ngưỡng `> 1`), 2 (cận biên `1 + 1`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `filtered_submissions`, `has_filters`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.locales` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: len(event.locales) <= 1 → không gán subject.help_text; P2: len(event.locales) > 1 → gán subject.help_text đa ngôn ngữ | không có | `len(event.locales)`: 0 (dưới biên), 1 (biên ngưỡng `> 1`), 2 (cận biên `1 + 1`) |
| `filtered_submissions` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None → fallback event.submissions.none(); P2: khác None → giữ nguyên đối tượng truyền vào | không có | Không có biên số – chỉ phân hoạch |
| `has_filters` | bool | Norm (mặc định hợp lệ) | P1: False (mặc định); P2: True | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-305-BB-01` | Phân hoạch | event.locales: P1 (["en"]); filtered_submissions: P1 (None); has_filters: P1 (False) | event có 1 locale "en", 2 submissions; stub super().__init__, submitters_for_event, filter_reachable | WriteSessionMailForm.__init__(form, event=event) | filtered_submissions là event.submissions.none(); has_filters is False; submissions.choices khớp danh sách; subject.help_text giữ nguyên; warnings == []; label_from_instance(obj) trả về obj.get_display_name() | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-02` | Phân hoạch | event.locales: P2 (["en", "de"]); filtered_submissions: P2 (custom_qs); has_filters: P2 (True) | event có 2 locales ["en", "de"], truyền filtered_submissions=custom_qs, has_filters=True | WriteSessionMailForm.__init__(form, event=event, filtered_submissions=custom_qs, has_filters=True) | filtered_submissions is custom_qs; has_filters is True; subject.help_text chứa hướng dẫn đa ngôn ngữ; warnings == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-03` | Cận biên | len(event.locales) = 0 (1 - 1, P1) | event.locales = [], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-04` | Biên | len(event.locales) = 1 (biên ngưỡng > 1, P1) | event.locales = ["en"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-05` | Cận biên | len(event.locales) = 2 (1 + 1, P2) | event.locales = ["en", "de"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text được gán chuỗi hướng dẫn đa ngôn ngữ | Đúng như kết quả mong đợi | **Pass** |
