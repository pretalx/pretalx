# Kiểm thử Hộp đen hợp nhất — V2-314 (`OutboxMailTable.value_template_role`)

- **File nguồn:** `src/pretalx/orga/tables/mail.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_314_OutboxMailTable_value_template_role.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Record.template.role | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài `len(role)`: 0 (`""`), 1 (`"a"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Record.template.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Record.template | P1: None → trả về None; P2: đối tượng template khác None → kiểm tra role | không có |
| Record.template.role | P1: None / "" (falsy) → trả về None; P2: chuỗi role khác rỗng → trả về record.template.role | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-314-BB-01` | Phân hoạch | record.template: P2; role: P2 | record.template = SimpleNamespace(role="new_submission") | value_template_role(record) | Trả về "new_submission" | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-02` | Phân hoạch | record.template: P2; role: P1 (None) | record.template = SimpleNamespace(role=None) | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-03` | Phân hoạch | record.template: P2; role: P1 ("") | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-04` | Phân hoạch | record.template: P1 (None) | record.template = None | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-05` | Biên | len(record.template.role) = 0 ("", P1) | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-06` | Cận biên | len(record.template.role) = 1 ("a", 0 + 1, P2) | record.template = SimpleNamespace(role="a") | value_template_role(record) | Trả về "a" | Đúng như kết quả mong đợi | **Pass** |
