# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-314` (`OutboxMailTable.value_template_role`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/mail.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_314_OutboxMailTable_value_template_role.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Vai trò của mẫu thư (record.template.role) | Độ dài chuỗi (bước nhảy 1 ký tự) | 14 ký tự | 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mẫu thư gắn với bản ghi (record.template).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mẫu thư gắn với bản ghi (record.template) | P1: None (trả về None); P2: có đối tượng mẫu thư (kiểm tra tiếp role) | không có |
| Vai trò của mẫu thư (record.template.role) | P1: None hoặc chuỗi rỗng (trả về None); P2: chuỗi khác rỗng (trả về đúng chuỗi role) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-314-BB-01` | Phân hoạch | record.template: P2; role: P2 | record.template = SimpleNamespace(role="new_submission") | value_template_role(record) | Trả về "new_submission" | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-02` | Phân hoạch | record.template: P2; role: P1 (None) | record.template = SimpleNamespace(role=None) | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-03` | Phân hoạch | record.template: P2; role: P1 ("") | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-04` | Phân hoạch | record.template: P1 (None) | record.template = None | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-05` | Biên | len(record.template.role) = 0 ("", P1) | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-06` | Cận biên | len(record.template.role) = 1 ("a", 0 + 1, P2) | record.template = SimpleNamespace(role="a") | value_template_role(record) | Trả về "a" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_314_OutboxMailTable_value_template_role.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_314_OutboxMailTable_value_template_role.py
"""V2-314 (OutboxMailTable.value_template_role) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): record.template.role
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record.template
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.tables.mail import OutboxMailTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_314_BB_01_template_with_role():
    record = SimpleNamespace(template=SimpleNamespace(role="new_submission"))
    assert (
        OutboxMailTable.value_template_role(SimpleNamespace(), record)
        == "new_submission"
    )

def test_V2_314_BB_02_template_with_none_role():
    record = SimpleNamespace(template=SimpleNamespace(role=None))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_03_template_with_empty_role():
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_04_no_template():
    record = SimpleNamespace(template=None)
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_314_BB_05_boundary_empty_role():
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_06_near_boundary_one_char_role():
    record = SimpleNamespace(template=SimpleNamespace(role="a"))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == "a"
```
