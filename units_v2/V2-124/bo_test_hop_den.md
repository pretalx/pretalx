# Kiểm thử Hộp đen hợp nhất — V2-124 (`SpeakerProfile.compute_guid`)

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_124_SpeakerProfile_compute_guid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã người dùng liên kết (self.user_id) | P1: có giá trị (truthy); P2: None hoặc falsy | — |
| Mã định danh của user (self.user.code) | P1: chuỗi khác rỗng (dùng tiền tố 'user' khi có user_id); P2: rỗng '' hoặc None (dùng lại self.code) | — |
| Mã hồ sơ diễn giả (self.code) | P1: chuỗi khác rỗng (dùng tiền tố 'speaker' khi không có user.code); P2: rỗng '' hoặc None (trả về None nếu cũng không có user.code) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-124-BB-01` | Phân hoạch | user_id: P1; user.code: P1; self.code: P1 | instance_id = UUID(...) | user_id=1, user.code='USR1', code='SPK1' | str(uuid5(instance_id, 'user:USR1')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-02` | Phân hoạch | user_id: P1; user.code: P2; self.code: P1 | instance_id = UUID(...) | user_id=1, user.code='', code='SPK1' | str(uuid5(instance_id, 'speaker:SPK1')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-03` | Phân hoạch | user_id: P2; self.code: P1 | instance_id = UUID(...) | user_id=None, user=None, code='SPK2' | str(uuid5(instance_id, 'speaker:SPK2')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-04` | Phân hoạch | user_id: P2; self.code: P2 | instance_id = UUID(...) | user_id=None, user=None, code='' | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-05` | Phân hoạch | user_id: P1; user.code: P2; self.code: P2 | instance_id = UUID(...) | user_id=5, user.code=None, code=None | None | Đúng như kết quả mong đợi | **Pass** |
