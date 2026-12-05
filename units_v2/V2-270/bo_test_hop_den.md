# Bộ kiểm thử Hộp đen hợp nhất — V2-270 (`I18nStrJSONEncoder.default`)

- **File nguồn:** `src/pretalx/common/text/serialize.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_270_I18nStrJSONEncoder_default.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `obj`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `obj` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: thể hiện của LazyI18nString → trả về str(obj); P2: không phải LazyI18nString nhưng lớp cha I18nJSONEncoder.default xử lý được | P3: không phải LazyI18nString và không thể serialize thành JSON → TypeError từ lớp cha | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-270-BB-01` | Phân hoạch | obj: P1 | Ngôn ngữ kích hoạt en, I18nStrJSONEncoder() | encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"})) | Trả về "Hello" (kiểu str) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-02` | Phân hoạch | obj: P2 | Stub I18nJSONEncoder.default trả về "super-result" | encoder.default(custom_obj) | Ủy quyền và trả về "super-result" từ super().default(custom_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-03` | Phân hoạch | obj: P3 | I18nStrJSONEncoder() không stub | encoder.default(object()) | Ném TypeError do không thể JSON-serialize | Đúng như kết quả mong đợi | **Pass** |
