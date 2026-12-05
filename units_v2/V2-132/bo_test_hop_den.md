# Bộ kiểm thử Hộp đen hợp nhất — V2-132 (`PretalxSerializer.get_with_fallback`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_132_PretalxSerializer_get_with_fallback.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `data & key`, `self.instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data & key` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: key có trong data với giá trị khác rỗng; P2: key có trong data với giá trị falsy (None/''/0); P3: key không có trong data | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác None và có thuộc tính key; P2: khác None nhưng không có thuộc tính key; P3: None | Không áp dụng | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-132-BB-01` | Phân hoạch | data/key: P1; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': 'New'}, 'title') | 'New' (ưu tiên data) | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-02` | Phân hoạch | data/key: P2 (giá trị falsy); self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': None}, 'title') | None (không fallback về 'Old') | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-03` | Phân hoạch | data/key: P3; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({}, 'title') | 'Old' | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-04` | Phân hoạch | data/key: P3; self.instance: P2 | self.instance = SimpleNamespace(other=1) | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-05` | Phân hoạch | data/key: P3; self.instance: P3 (None) | self.instance = None | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |
