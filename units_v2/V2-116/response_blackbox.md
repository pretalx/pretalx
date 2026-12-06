# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-116` (`collect_signal`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/context_processors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_116_collect_signal.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách phản hồi từ signal.send_robust | Số lượng phần tử (bước nhảy 1) | 3 phản hồi | 0 (biên, không thể < 0), 1, 2 (cận biên) |
| Danh sách giá trị trong một response dạng list | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Từ điển đối số truyền vào (kwargs).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách phản hồi từ signal.send_robust | P1: rỗng []; P2: chứa giá trị đơn không phải Exception và không phải list; P3: chứa phần tử là list; P4: chứa Exception đơn lẻ | — |
| Danh sách giá trị trong một response dạng list | P1: rỗng []; P2: chỉ chứa giá trị thường; P3: chứa cả giá trị thường và Exception | — |
| Từ điển đối số truyền vào (kwargs) | P1: dict rỗng {} hoặc có đối số hợp lệ | P2: không phải kiểu ánh xạ (ví dụ None) gây lỗi TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-116-BB-01` | Phân hoạch | signal: P1; kwargs: P1 | signal.send_robust trả về [] | collect_signal(signal, {}) | Trả về [] và chuyển tiếp kwargs cho send_robust | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-02` | Phân hoạch | signal: P2; kwargs: P1 | signal.send_robust trả về [('r1', {'label': 'A'}), ('r2', 'item')] | collect_signal(signal, {'sender': 'ev'}) | Trả về [{'label': 'A'}, 'item'] và nhận sender='ev' | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-03` | Phân hoạch | signal: P3; kwargs: P1 | signal.send_robust trả về [('r1', ['a', ValueError('err'), 'b'])] | collect_signal(signal, {}) | Trả về ['a', 'b'] (lọc bỏ ValueError) | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-04` | Phân hoạch | signal: P4; kwargs: P1 | signal.send_robust trả về [('r1', RuntimeError('boom'))] | collect_signal(signal, {}) | Trả về [] (bỏ qua RuntimeError) | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-05` | Phân hoạch | signal: P2 + P3 + P4; kwargs: P1 | signal.send_robust trả về hỗn hợp: giá trị đơn, list có Exception, và Exception đơn | collect_signal(signal, {'k': 1}) | Trả về các giá trị hợp lệ theo đúng thứ tự, bỏ qua mọi Exception | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-06` | Phân hoạch | signal: P1; kwargs: P2 | signal hợp lệ | collect_signal(signal, None) | Ném TypeError khi giải nén **kwargs | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-07` | Biên | số phần tử send_robust: 0 (min, vòng lặp 0 lần) | signal trả về [] | collect_signal(signal, {}) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-08` | Cận biên | số phần tử send_robust: 1 (min+1, vòng lặp 1 lần) | signal trả về [('r1', 'only')] | collect_signal(signal, {}) | ['only'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-09` | Cận biên | số phần tử send_robust: 2 (vòng lặp 2 lần) | signal trả về [('r1', 'first'), ('r2', 'second')] | collect_signal(signal, {}) | ['first', 'second'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-10` | Biên | độ dài response khi là list: 0 (min) | signal trả về [('r1', [])] | collect_signal(signal, {}) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-11` | Cận biên | độ dài response khi là list: 1 (min+1) | signal trả về [('r1', ['x'])] | collect_signal(signal, {}) | ['x'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-116-BB-12` | Cận biên | độ dài response khi là list: 2 (1 hợp lệ + 1 Exception) | signal trả về [('r1', ['x', KeyError('k')])] | collect_signal(signal, {}) | ['x'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_116_collect_signal.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_116_collect_signal.py
"""V2-116 (collect_signal) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): danh sách phản hồi từ signal.send_robust, danh sách giá trị trong một response dạng list
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.context_processors import collect_signal

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_signal(responses):
    calls = []

    def send_robust(**kwargs):
        calls.append(kwargs)
        return responses

    return SimpleNamespace(send_robust=send_robust, calls=calls)

def test_V2_116_BB_01():
    sig = _make_signal([])
    assert collect_signal(sig, {}) == []
    assert sig.calls == [{}]

def test_V2_116_BB_02():
    sig = _make_signal([("r1", {"label": "A"}), ("r2", "item")])
    assert collect_signal(sig, {"sender": "ev"}) == [{"label": "A"}, "item"]
    assert sig.calls == [{"sender": "ev"}]

def test_V2_116_BB_03():
    sig = _make_signal([("r1", ["a", ValueError("err"), "b"])])
    assert collect_signal(sig, {}) == ["a", "b"]

def test_V2_116_BB_04():
    sig = _make_signal([("r1", RuntimeError("boom"))])
    assert collect_signal(sig, {}) == []

def test_V2_116_BB_05():
    sig = _make_signal(
        [
            ("r1", "single"),
            ("r2", ["from_list", TypeError("bad")]),
            ("r3", ValueError("ignored")),
        ]
    )
    assert collect_signal(sig, {"k": 1}) == ["single", "from_list"]
    assert sig.calls == [{"k": 1}]

def test_V2_116_BB_06():
    sig = _make_signal([])
    with pytest.raises(TypeError):
        collect_signal(sig, None)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_signal_bva(responses):
    return SimpleNamespace(send_robust=lambda **kwargs: responses)

def test_V2_116_BB_07():
    assert collect_signal(_make_signal_bva([]), {}) == []

def test_V2_116_BB_08():
    assert collect_signal(_make_signal_bva([("r1", "only")]), {}) == ["only"]

def test_V2_116_BB_09():
    assert collect_signal(_make_signal_bva([("r1", "first"), ("r2", "second")]), {}) == [
        "first",
        "second",
    ]

def test_V2_116_BB_10():
    assert collect_signal(_make_signal_bva([("r1", [])]), {}) == []

def test_V2_116_BB_11():
    assert collect_signal(_make_signal_bva([("r1", ["x"])]), {}) == ["x"]

def test_V2_116_BB_12():
    assert collect_signal(_make_signal_bva([("r1", ["x", KeyError("k")])]), {}) == ["x"]
```
