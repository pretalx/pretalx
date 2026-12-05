# Bộ kiểm thử Hộp đen hợp nhất — V2-386 (`Question.icon_url`)

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_386_Question_icon_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.show_icon`, `self.event.slug`, `self.pk`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.show_icon` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (hiển thị icon); P2: False (ẩn icon) | - | không có biên số – chỉ phân hoạch (bool) |
| `self.event.slug` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: slug hợp lệ (vd. "demo") | - | không có biên số – chỉ phân hoạch |
| `self.pk` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khóa chính nguyên dương (vd. 42) | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-386-BB-01` | Phân hoạch | show_icon: P1; slug: P1; pk: P1 | event.slug="demo", pk=42 | Question.icon_url.func(q) với show_icon=True | URL trả về bởi reverse("api:question-icon", kwargs={"event": "demo", "pk": 42}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-386-BB-02` | Phân hoạch | show_icon: P2; slug: P1; pk: P1 | event.slug="demo", pk=42 | Question.icon_url.func(q) với show_icon=False | None, không gọi reverse | Đúng như kết quả mong đợi | **Pass** |
