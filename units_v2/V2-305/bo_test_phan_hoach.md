# V2-305 · `WriteSessionMailForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 116–139)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_305_WriteSessionMailForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event.locales``, ``filtered_submissions``, ``has_filters``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``event.locales``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.locales` | P1: `len(event.locales) <= 1` → không gán `subject.help_text`; P2: `len(event.locales) > 1` → gán `subject.help_text` đa ngôn ngữ | không có | `len(event.locales)`: 0 (dưới biên), 1 (biên ngưỡng `> 1`), 2 (cận biên `1 + 1`) |
| `filtered_submissions` | P1: `None` → fallback `event.submissions.none()`; P2: khác `None` → giữ nguyên đối tượng truyền vào | không có | không có biên số – chỉ phân hoạch |
| `has_filters` | P1: `False` (mặc định); P2: `True` | không có | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-305-BB-01 | `event.locales`: P1 (`["en"]`); `filtered_submissions`: P1 (`None`); `has_filters`: P1 (`False`) | `event` có 1 locale `"en"`, 2 submissions; stub `super().__init__`, `submitters_for_event`, `filter_reachable` | `WriteSessionMailForm.__init__(form, event=event)` | `filtered_submissions` là `event.submissions.none()`; `has_filters is False`; `submissions.choices` khớp danh sách; `subject.help_text` giữ nguyên; `warnings == []`; `label_from_instance(obj)` trả về `obj.get_display_name()` | Đúng như kết quả mong đợi | Pass |
| V2-305-BB-02 | `event.locales`: P2 (`["en", "de"]`); `filtered_submissions`: P2 (`custom_qs`); `has_filters`: P2 (`True`) | `event` có 2 locales `["en", "de"]`, truyền `filtered_submissions=custom_qs`, `has_filters=True` | `WriteSessionMailForm.__init__(form, event=event, filtered_submissions=custom_qs, has_filters=True)` | `filtered_submissions is custom_qs`; `has_filters is True`; `subject.help_text` chứa hướng dẫn đa ngôn ngữ; `warnings == []` | Đúng như kết quả mong đợi | Pass |
