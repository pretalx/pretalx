# Bộ kiểm thử Hộp đen hợp nhất — V2-301 (`Recipient.get_locale_for_event`)

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_301_Recipient_get_locale_for_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._speaker`, `event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._speaker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng speaker khác None (có effective_locale) → trả về self._speaker.effective_locale; P2: None → ủy quyền sang self.user.get_locale_for_event(event) | không có | không có biên số – chỉ phân hoạch |
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Event truyền vào get_locale_for_event | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-301-BB-01` | Phân hoạch | self._speaker: P1; event: P1 | self._speaker.effective_locale = "de", self.user có get_locale_for_event | get_locale_for_event(event) | Trả về "de", không gọi self.user.get_locale_for_event | Đúng như kết quả mong đợi | **Pass** |
| `V2-301-BB-02` | Phân hoạch | self._speaker: P2; event: P1 | self._speaker = None, self.user.get_locale_for_event(event) trả về "en" | get_locale_for_event(event) | Gọi self.user.get_locale_for_event(event) và trả về "en" | Đúng như kết quả mong đợi | **Pass** |
