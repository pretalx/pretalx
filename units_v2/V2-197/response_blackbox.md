# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-197` (`CfP.copy_data_from`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_197_CfP_copy_data_from.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số thuộc tính bỏ qua (skip_attributes) | Số lượng phần tử (bước nhảy 1) | 3 thuộc tính | 0 (không thể < 0), 1, 5, 6 (tối đa 6 thuộc tính có thể sao chép) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng CfP nguồn (other_cfp).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng CfP nguồn (other_cfp) | P1: Có đủ 6 thuộc tính (headline, text, opening, deadline, settings, fields) | P2: Thiếu ít nhất 1 thuộc tính cần sao chép (ném AttributeError) |
| Danh sách thuộc tính bỏ qua (skip_attributes) | P1: None hoặc rỗng (sao chép đủ 6 thuộc tính); P2: Chứa một phần trong 6 thuộc tính (bỏ qua các thuộc tính đó); P3: Chứa đủ cả 6 thuộc tính (không sao chép thuộc tính nào); P4: Chứa tên ngoài danh sách 6 thuộc tính (vẫn sao chép đủ 6 thuộc tính) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-197-BB-01` | Phân hoạch | other_cfp: P1; skip_attributes: P1 (None) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=None) | Cả 6 thuộc tính của self bằng other_cfp, self.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-02` | Phân hoạch | other_cfp: P1; skip_attributes: P2 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['deadline', 'settings']) | deadline và settings giữ nguyên; 4 thuộc tính còn lại bằng other_cfp; gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-03` | Phân hoạch | other_cfp: P1; skip_attributes: P3 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Cả 6 thuộc tính của self giữ nguyên; vẫn gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-04` | Phân hoạch | other_cfp: P1; skip_attributes: P4 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['nonexistent']) | Cả 6 thuộc tính của self bằng other_cfp; gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-05` | Phân hoạch | other_cfp: P2; skip_attributes: P1 | other_cfp thiếu thuộc tính fields | CfP.copy_data_from(self, other_cfp) | Ném AttributeError, không gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-06` | Biên | len(skip_attributes) = 0 (min) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=[]) | Sao chép đủ 6 thuộc tính, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-07` | Cận biên | len(skip_attributes) = 1 (min+1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline']) | Giữ nguyên headline, sao chép 5 thuộc tính còn lại, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-08` | Cận biên | len(skip_attributes) = 5 (max-1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings']) | Chỉ sao chép fields, 5 thuộc tính còn lại giữ nguyên, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-09` | Biên | len(skip_attributes) = 6 (max) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Không sao chép thuộc tính nào, vẫn gọi self.save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_197_CfP_copy_data_from.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_197_CfP_copy_data_from.py
"""V2-197 (CfP.copy_data_from) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): skip_attributes
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): other_cfp
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.submission.models.cfp import CfP

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

ALL_ATTRS = ["headline", "text", "opening", "deadline", "settings", "fields"]

def _make_pair():
    target = SimpleNamespace(
        headline="old_h",
        text="old_t",
        opening="old_o",
        deadline="old_d",
        settings={"old": 1},
        fields={"old": 2},
        save=MagicMock(),
    )
    source = SimpleNamespace(
        headline="new_h",
        text="new_t",
        opening="new_o",
        deadline="new_d",
        settings={"new": 1},
        fields={"new": 2},
    )
    return target, source

def test_V2_197_BB_01_copy_all_when_skip_none():
    target, source = _make_pair()
    result = CfP.copy_data_from(target, source, skip_attributes=None)
    assert result is None
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()

def test_V2_197_BB_02_skip_partial_attributes():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["deadline", "settings"])
    assert target.deadline == "old_d"
    assert target.settings == {"old": 1}
    for attr in ["headline", "text", "opening", "fields"]:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()

def test_V2_197_BB_03_skip_all_clonable_attributes():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    assert target.headline == "old_h"
    assert target.text == "old_t"
    assert target.opening == "old_o"
    assert target.deadline == "old_d"
    assert target.settings == {"old": 1}
    assert target.fields == {"old": 2}
    target.save.assert_called_once()

def test_V2_197_BB_04_skip_unknown_attribute_copies_all():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["nonexistent"])
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()

def test_V2_197_BB_05_missing_attribute_raises():
    target, _ = _make_pair()
    incomplete_source = SimpleNamespace(
        headline="new_h",
        text="new_t",
        opening="new_o",
        deadline="new_d",
        settings={"new": 1},
    )
    with pytest.raises(AttributeError):
        CfP.copy_data_from(target, incomplete_source)
    target.save.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_197_BB_06_boundary_skip_zero():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=[])
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()

def test_V2_197_BB_07_near_boundary_skip_one():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=["headline"])
    assert target.headline == "old_h"
    for attr in ALL_ATTRS[1:]:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()

def test_V2_197_BB_08_near_boundary_skip_five_leaves_one():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS[:-1])
    for attr in ALL_ATTRS[:-1]:
        assert getattr(target, attr) != getattr(source, attr)
    assert target.fields == source.fields
    target.save.assert_called_once()

def test_V2_197_BB_09_boundary_skip_all_six():
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) != getattr(source, attr)
    target.save.assert_called_once()
```
