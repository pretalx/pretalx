# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-258` (`ActionsColumn.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_258_ActionsColumn___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số hành động truyền vào (actions) | Số lượng phần tử (bước nhảy 1) | 1 hành động | 0 hành động (từ điển rỗng {}, min, không thể < 0), 1 hành động (cận biên dưới), 2 hành động (nhiều phần tử) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ loại khỏi xuất dữ liệu (exclude_from_export).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Từ điển hành động (actions) | P1: từ điển rỗng {} → self.actions = {}; P2: có khóa trùng default_actions → gộp bản sao mặc định với giá trị mới; P3: có khóa mới không thuộc default_actions → lưu trực tiếp | P4: None (giá trị mặc định nhưng gây AttributeError khi gọi actions.items()) |
| Cờ loại khỏi xuất dữ liệu (exclude_from_export) | P1: không truyền → mặc định True; P2: truyền False → giữ nguyên False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-258-BB-01` | Phân hoạch | actions: P1; exclude_from_export: P1 | ActionsColumn mặc định | ActionsColumn(actions={}) | col.orderable is False, col.exclude_from_export is True, col.actions == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-02` | Phân hoạch | actions: P2; exclude_from_export: P1 | default_actions có khóa "copy" | ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}}) | col.actions["copy"] kế thừa thuộc tính của default_actions["copy"] và ghi đè url, icon; default_actions["copy"] gốc không bị sửa | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-03` | Phân hoạch | actions: P3; exclude_from_export: P2 | default_actions không có khóa "archive" | ActionsColumn(actions={"archive": {"icon": "archive", "url": "urls.archive"}}, exclude_from_export=False) | col.exclude_from_export is False, col.orderable is False, col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-04` | Phân hoạch | actions: P4 (None mặc định) | Không truyền actions | ActionsColumn() | Mong đợi khởi tạo col.actions == {}; thực tế ném AttributeError [NGHI LỖI: tham số mặc định actions=None nhưng không kiểm tra None trước khi gọi actions.items()] | Fail (NGHI LỖI: actions=None gây AttributeError) | **Fail** |
| `V2-258-BB-05` | Biên | len(actions) = 0 (min, không thể < 0) | ActionsColumn mặc định | ActionsColumn(actions={}) | col.actions == {} và col.orderable is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-06` | Cận biên | len(actions) = 1 (cận biên dưới, 1 khóa) | ActionsColumn mặc định | ActionsColumn(actions={"send": {"url": "urls.mail"}}) | len(col.actions) == 1, col.actions["send"]["url"] == "urls.mail", giữ nguyên icon="envelope" từ default_actions | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-07` | Cận biên | len(actions) = 2 (nhiều phần tử) | ActionsColumn mặc định | ActionsColumn(actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}}) | len(col.actions) == 2, có cả khóa "copy" đã gộp và khóa "custom" mới | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_258_ActionsColumn___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_258_ActionsColumn___init.py
"""V2-258 (ActionsColumn.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT): actions
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exclude_from_export
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import copy
import pytest
from pretalx.common.tables.columns import ActionsColumn

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_258_BB_01():
    col = ActionsColumn(actions={})
    assert col.orderable is False
    assert col.exclude_from_export is True
    assert col.actions == {}

def test_V2_258_BB_02():
    original_copy = copy.deepcopy(ActionsColumn.default_actions["copy"])
    col = ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}})
    assert col.actions["copy"]["url"] == "urls.custom"
    assert col.actions["copy"]["icon"] == "link"
    assert col.actions["copy"]["color"] == original_copy["color"]
    assert col.actions["copy"]["permission"] == original_copy["permission"]
    assert ActionsColumn.default_actions["copy"] == original_copy

def test_V2_258_BB_03():
    col = ActionsColumn(
        actions={"archive": {"icon": "archive", "url": "urls.archive"}},
        exclude_from_export=False,
    )
    assert col.exclude_from_export is False
    assert col.orderable is False
    assert col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}}

# NGHI LỖI: tham số mặc định actions=None nhưng không kiểm tra None trước khi gọi actions.items(), gây AttributeError
def test_V2_258_BB_04():
    col = ActionsColumn()
    assert col.actions == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_258_BB_05():
    col = ActionsColumn(actions={})
    assert col.actions == {}
    assert col.orderable is False

def test_V2_258_BB_06():
    col = ActionsColumn(actions={"send": {"url": "urls.mail"}})
    assert len(col.actions) == 1
    assert col.actions["send"]["url"] == "urls.mail"
    assert col.actions["send"]["icon"] == "envelope"

def test_V2_258_BB_07():
    col = ActionsColumn(
        actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}}
    )
    assert len(col.actions) == 2
    assert col.actions["copy"]["color"] == "primary"
    assert col.actions["copy"]["icon"] == "copy"
    assert col.actions["custom"] == {"icon": "star"}
```
