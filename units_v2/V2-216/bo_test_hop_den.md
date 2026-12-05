# Bộ kiểm thử Hộp đen hợp nhất — V2-216 (`PretalxViewSetMixin.get_serializer_context`)

- **File nguồn:** `src/pretalx/api/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_216_PretalxViewSetMixin_get_serializer_context.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.request.GET["lang"]`, `self.api_version`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có event với danh sách locales; P2: None | — | không có biên số – chỉ phân hoạch |
| `self.request.GET["lang"]` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có giá trị thuộc self.event.locales (ví dụ "de"); P2: không có hoặc rỗng (None, ""); P3: có giá trị nhưng không thuộc self.event.locales (ví dụ "fr") | — | không có biên số – chỉ phân hoạch |
| `self.api_version` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi phiên bản (ví dụ "v1") hoặc None | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-216-BB-01` | Phân hoạch | event: P1; lang: P1; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={"lang": "de"} | view.get_serializer_context() | context chứa "api_version": "v1" và "override_locale": "de" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-02` | Phân hoạch | event: P1; lang: P2; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-03` | Phân hoạch | event: P1; lang: P3; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={"lang": "fr"} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-04` | Phân hoạch | event: P2; lang: P1; api_version: P1 | event=None, api_version="v1", GET={"lang": "en"} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |
