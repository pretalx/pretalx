# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-138` (`BaseCfPStep.get_prev_applicable`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_138_BaseCfPStep_get_prev_applicable.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi bước trước (self._previous) | Số lượng phần tử (bước nhảy 1) | 3 bước | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái khả dụng bước trước (is_applicable), Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bước trước (self._previous) | P1: không có thuộc tính hoặc bằng None; P2: có 1 bước trước; P3: có từ 2 bước trước trở lên | Không áp dụng |
| Trạng thái khả dụng bước trước (is_applicable) | P1: bước kế trước khả dụng (True); P2: bước kế trước không khả dụng nhưng bước xa hơn khả dụng; P3: tất cả bước trước đều không khả dụng (False) | Không áp dụng |
| Yêu cầu HTTP (request) | P1: đối tượng yêu cầu hợp lệ truyền vào bước trước | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-138-BB-01` | Phân hoạch | _previous: P1 (không có thuộc tính _previous); request: P1 | step = BaseCfPStep(event) chưa gắn _previous | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-02` | Phân hoạch | _previous: P2; is_applicable: P1 (True); request: P1 | step._previous = prev1, prev1.is_applicable(request) -> True | step.get_prev_applicable(request) | Trả về prev1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-03` | Phân hoạch | _previous: P3; is_applicable: P2 (prev1 False và prev2 True); request: P1 | step._previous = prev1, prev1._previous = prev2, prev1.is_applicable=False, prev2.is_applicable=True | step.get_prev_applicable(request) | Trả về prev2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-04` | Phân hoạch | _previous: P3; is_applicable: P3 (tất cả False); request: P1 | step._previous = prev1, prev1._previous = prev2, cả prev1 và prev2 có is_applicable=False | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-05` | Biên | Độ sâu chuỗi _previous = 0 (_previous = None) | step._previous = None | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-06` | Cận biên | Độ sâu chuỗi _previous = 1 (1 bước trước; khả dụng) | step._previous = s1, s1.is_applicable=True, s1._previous = None | step.get_prev_applicable(request) | Trả về s1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-07` | Cận biên | Độ sâu chuỗi _previous = 2 (bước 1 không khả dụng; bước 2 khả dụng) | step._previous = s1 (False), s1._previous = s2 (True) | step.get_prev_applicable(request) | Trả về s2 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_138_BaseCfPStep_get_prev_applicable.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_138_BaseCfPStep_get_prev_applicable.py
"""V2-138 (BaseCfPStep.get_prev_applicable) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): độ dài chuỗi bước trước (self._previous)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): trạng thái khả dụng bước trước (is_applicable), request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.cfp.flow.base import BaseCfPStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _Step(BaseCfPStep):
    def __init__(self, applicable=True, previous=None):
        super().__init__(event=SimpleNamespace())
        self._applicable = applicable
        if previous is not None:
            self._previous = previous

    def is_applicable(self, request):
        return self._applicable

def test_V2_138_BB_01_no_previous_attribute():
    step = _Step()
    assert step.get_prev_applicable(SimpleNamespace()) is None

def test_V2_138_BB_02_direct_previous_is_applicable():
    prev1 = _Step(applicable=True)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is prev1

def test_V2_138_BB_03_skips_inapplicable_previous_recursively():
    prev2 = _Step(applicable=True)
    prev1 = _Step(applicable=False, previous=prev2)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is prev2

def test_V2_138_BB_04_all_previous_inapplicable_returns_none():
    prev2 = _Step(applicable=False)
    prev1 = _Step(applicable=False, previous=prev2)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _Step_bva(BaseCfPStep):
    def __init__(self, applicable=True, previous=None):
        super().__init__(event=SimpleNamespace())
        self._applicable = applicable
        self._previous = previous

    def is_applicable(self, request):
        return self._applicable

def test_V2_138_BB_05_boundary_depth_0():
    step = _Step_bva(previous=None)
    assert step.get_prev_applicable(SimpleNamespace()) is None

def test_V2_138_BB_06_near_boundary_depth_1():
    s1 = _Step_bva(applicable=True, previous=None)
    step = _Step_bva(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s1

def test_V2_138_BB_07_near_boundary_depth_2():
    s2 = _Step_bva(applicable=True, previous=None)
    s1 = _Step_bva(applicable=False, previous=s2)
    step = _Step_bva(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s2
```
