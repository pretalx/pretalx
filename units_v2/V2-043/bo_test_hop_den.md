# Bộ kiểm thử Hộp đen hợp nhất — V2-043 (`SpeakerOrgaSerializer.__init__`)

- **File nguồn:** `src/pretalx/api/serializers/speaker.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_043_SpeakerOrgaSerializer___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `field có trong self.fields`, `cfp.request_<field> / cfp.require_<field>`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có event | P2: None | không có biên số – chỉ phân hoạch |
| `field có trong self.fields` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: đã bị loại bởi ?fields/omit | - | không có biên số – chỉ phân hoạch |
| `cfp.request_<field> / cfp.require_<field>` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: request=False (bỏ field); P2: request=True, require=False (optional); P3: request=True, require=True (required) | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U179-BB-01` | Phân hoạch | event: P1; field: P1; cfp: P1 | cfp.request_avatar=False, request_availabilities=False | SpeakerOrgaSerializer(context có event) | 'avatar' và 'availabilities' bị pop khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `U179-BB-02` | Phân hoạch | event: P1; field: P1; cfp: P2 | request_avatar=True, require_avatar=False | SpeakerOrgaSerializer(context có event) | 'avatar' còn trong fields, required=False | Đúng như kết quả mong đợi | **Pass** |
| `U179-BB-03` | Phân hoạch | event: P1; field: P2; cfp: P3 | request_availabilities=True, require_availabilities=True; cfp.request_avatar=False | SpeakerOrgaSerializer(context có event, omit=['avatar']) | Không lỗi KeyError ('avatar' bị bỏ qua vì không có trong fields); fields['availabilities'].required=True | Đúng như kết quả mong đợi | **Pass** |
| `U179-BB-04` | Phân hoạch | event: P2 | Không event | SpeakerOrgaSerializer() | Không lỗi; 'avatar' và 'availabilities' vẫn trong fields với required mặc định | Đúng như kết quả mong đợi | **Pass** |
