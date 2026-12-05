# U179 · `SpeakerOrgaSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 115–124)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U179_SpeakerOrgaSerializer___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.event`, `field có trong self.fields`, `cfp.request_<field> / cfp.require_<field>`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có event | P2: None | không có biên số – chỉ phân hoạch |
| field có trong self.fields | P1: có; P2: đã bị loại bởi ?fields/omit |  | không có biên số – chỉ phân hoạch |
| cfp.request_<field> / cfp.require_<field> | P1: request=False (bỏ field); P2: request=True, require=False (optional); P3: request=True, require=True (required) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U179-BB-01 | event: P1; field: P1; cfp: P1 | cfp.request_avatar=False, request_availabilities=False | SpeakerOrgaSerializer(context có event) | 'avatar' và 'availabilities' bị pop khỏi fields | Đúng như kết quả mong đợi | Pass |
| U179-BB-02 | event: P1; field: P1; cfp: P2 | request_avatar=True, require_avatar=False | SpeakerOrgaSerializer(context có event) | 'avatar' còn trong fields, required=False | Đúng như kết quả mong đợi | Pass |
| U179-BB-03 | event: P1; field: P2; cfp: P3 | request_availabilities=True, require_availabilities=True; cfp.request_avatar=False | SpeakerOrgaSerializer(context có event, omit=['avatar']) | Không lỗi KeyError ('avatar' bị bỏ qua vì không có trong fields); fields['availabilities'].required=True | Đúng như kết quả mong đợi | Pass |
| U179-BB-04 | event: P2 | Không event | SpeakerOrgaSerializer() | Không lỗi; 'avatar' và 'availabilities' vẫn trong fields với required mặc định | Đúng như kết quả mong đợi | Pass |
