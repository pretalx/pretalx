# Kiểm thử Hộp đen hợp nhất — V2-043 (`SpeakerOrgaSerializer.__init__`)

- **File nguồn:** `src/pretalx/api/serializers/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_043_SpeakerOrgaSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có event | P2: None |
| Field có trong self.fields | P1: có; P2: đã bị loại bởi ?fields/omit | — |
| Cfp.request_<field> / cfp.require_<field> | P1: request=False (bỏ field); P2: request=True, require=False (optional); P3: request=True, require=True (required) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-043-BB-01` | Phân hoạch | event: P1; field: P1; cfp: P1 | cfp.request_avatar=False, request_availabilities=False | SpeakerOrgaSerializer(context có event) | 'avatar' và 'availabilities' bị pop khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-02` | Phân hoạch | event: P1; field: P1; cfp: P2 | request_avatar=True, require_avatar=False | SpeakerOrgaSerializer(context có event) | 'avatar' còn trong fields, required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-03` | Phân hoạch | event: P1; field: P2; cfp: P3 | request_availabilities=True, require_availabilities=True; cfp.request_avatar=False | SpeakerOrgaSerializer(context có event, omit=['avatar']) | Không lỗi KeyError ('avatar' bị bỏ qua vì không có trong fields); fields['availabilities'].required=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-04` | Phân hoạch | event: P2 | Không event | SpeakerOrgaSerializer() | Không lỗi; 'avatar' và 'availabilities' vẫn trong fields với required mặc định | Đúng như kết quả mong đợi | **Pass** |
