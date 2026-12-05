# Kiểm thử Hộp đen hợp nhất — V2-270 (`I18nStrJSONEncoder.default`)

- **File nguồn:** `src/pretalx/common/text/serialize.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_270_I18nStrJSONEncoder_default.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Obj | P1: thể hiện của LazyI18nString → trả về str(obj); P2: không phải LazyI18nString nhưng lớp cha I18nJSONEncoder.default xử lý được | P3: không phải LazyI18nString và không thể serialize thành JSON → TypeError từ lớp cha |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-270-BB-01` | Phân hoạch | obj: P1 | Ngôn ngữ kích hoạt en, I18nStrJSONEncoder() | encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"})) | Trả về "Hello" (kiểu str) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-02` | Phân hoạch | obj: P2 | Stub I18nJSONEncoder.default trả về "super-result" | encoder.default(custom_obj) | Ủy quyền và trả về "super-result" từ super().default(custom_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-03` | Phân hoạch | obj: P3 | I18nStrJSONEncoder() không stub | encoder.default(object()) | Ném TypeError do không thể JSON-serialize | Đúng như kết quả mong đợi | **Pass** |
