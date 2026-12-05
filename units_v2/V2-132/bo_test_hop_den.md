# Kiểm thử Hộp đen hợp nhất — V2-132 (`PretalxSerializer.get_with_fallback`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_132_PretalxSerializer_get_with_fallback.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Data & key | P1: key có trong data với giá trị khác rỗng; P2: key có trong data với giá trị falsy (None/''/0); P3: key không có trong data | Không áp dụng |
| Self.instance | P1: khác None và có thuộc tính key; P2: khác None nhưng không có thuộc tính key; P3: None | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-132-BB-01` | Phân hoạch | data/key: P1; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': 'New'}, 'title') | 'New' (ưu tiên data) | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-02` | Phân hoạch | data/key: P2 (giá trị falsy); self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': None}, 'title') | None (không fallback về 'Old') | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-03` | Phân hoạch | data/key: P3; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({}, 'title') | 'Old' | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-04` | Phân hoạch | data/key: P3; self.instance: P2 | self.instance = SimpleNamespace(other=1) | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-05` | Phân hoạch | data/key: P3; self.instance: P3 (None) | self.instance = None | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |
