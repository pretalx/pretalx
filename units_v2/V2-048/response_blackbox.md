# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-048` (`find_slots`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/components.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_048_find_slots.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử của danh sách nút (nodelist) | Số lượng phần tử (bước nhảy 1) | 2 nút | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số danh sách con của nút thường (child_nodelists) | Số lượng phần tử (bước nhảy 1) | 2 thuộc tính | Mốc rỗng 0: 0, 1 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách nút đầu vào (nodelist) | P1: Rỗng []; P2: Chứa SlotNode trực tiếp; P3: Chứa ComponentNode (kể cả có SlotNode bên trong — bỏ qua); P4: Chứa nút thường có child_nodelists trỏ tới danh sách con chứa SlotNode; P5: Chứa nút thường có child_nodelists rỗng hoặc trỏ tới thuộc tính None/rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-048-BB-01` | Phân hoạch | nodelist: P1 | — | nodelist=[] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-02` | Phân hoạch | nodelist: P2 | s1 là SlotNode | nodelist=[s1] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-03` | Phân hoạch | nodelist: P3 | comp là ComponentNode có nodelist=[inner_slot] | nodelist=[comp] | [] (không duyệt vào ComponentNode) | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-04` | Phân hoạch | nodelist: P4 | wrapper là nút thường có child_nodelists=("nodelist_true",) với nodelist_true=[s_nested] | nodelist=[wrapper] | [s_nested] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-05` | Phân hoạch | nodelist: P5 | wrapper là nút thường có child_nodelists=("missing", "empty") với empty=[] | nodelist=[wrapper] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-06` | Biên | nodelist: 0 nút ([]) | — | nodelist=[] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-07` | Cận biên | nodelist: 1 nút | s1 là SlotNode | nodelist=[s1] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-08` | Cận biên | nodelist: 2 nút | s1, s2 là SlotNode | nodelist=[s1, s2] | [s1, s2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-09` | Biên | child_nodelists: 0 thuộc tính (()) | nút thường có child_nodelists=() | nodelist=[node] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-10` | Cận biên | child_nodelists: 1 thuộc tính | nút thường có child_nodelists=("a",), a=[s1] | nodelist=[node] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-11` | Cận biên | child_nodelists: 2 thuộc tính | nút thường có child_nodelists=("a", "b"), a=[s1], b=[s2] | nodelist=[node] | [s1, s2] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_048_find_slots.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_048_find_slots.py
"""V2-048 (find_slots) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): nodelist
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.components import ComponentNode, SlotNode, find_slots
from pretalx.common.components import SlotNode, find_slots

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_slot():
    return SlotNode.__new__(SlotNode)

def _make_component(children=()):
    comp = ComponentNode.__new__(ComponentNode)
    comp.child_nodelists = ("nodelist",)
    comp.nodelist = list(children)
    return comp

def test_V2_048_BB_01_empty_nodelist():
    assert list(find_slots([])) == []

def test_V2_048_BB_02_direct_slot_node():
    s1 = _make_slot()
    assert list(find_slots([s1])) == [s1]

def test_V2_048_BB_03_nested_component_node_ignored():
    inner = _make_slot()
    comp = _make_component([inner])
    assert list(find_slots([comp])) == []

def test_V2_048_BB_04_regular_node_recurses_into_child_nodelist():
    s_nested = _make_slot()
    wrapper = SimpleNamespace(child_nodelists=("nodelist_true",), nodelist_true=[s_nested])
    assert list(find_slots([wrapper])) == [s_nested]

def test_V2_048_BB_05_regular_node_missing_or_empty_children():
    wrapper = SimpleNamespace(child_nodelists=("missing", "empty"), empty=[])
    assert list(find_slots([wrapper])) == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_048_BB_06_nodelist_len_0():
    assert list(find_slots([])) == []

def test_V2_048_BB_07_nodelist_len_1():
    s1 = _make_slot()
    assert list(find_slots([s1])) == [s1]

def test_V2_048_BB_08_nodelist_len_2():
    s1, s2 = _make_slot(), _make_slot()
    assert list(find_slots([s1, s2])) == [s1, s2]

def test_V2_048_BB_09_child_nodelists_len_0():
    node = SimpleNamespace(child_nodelists=())
    assert list(find_slots([node])) == []

def test_V2_048_BB_10_child_nodelists_len_1():
    s1 = _make_slot()
    node = SimpleNamespace(child_nodelists=("a",), a=[s1])
    assert list(find_slots([node])) == [s1]

def test_V2_048_BB_11_child_nodelists_len_2():
    s1, s2 = _make_slot(), _make_slot()
    node = SimpleNamespace(child_nodelists=("a", "b"), a=[s1], b=[s2])
    assert list(find_slots([node])) == [s1, s2]
```
