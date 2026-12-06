# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-224` (`BaseCfPStep.get_prev_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_224_BaseCfPStep_get_prev_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.get_prev_applicable(request) (bước trước khả dụng với request) | P1: tồn tại bước trước (prev truthy) → trả về prev.get_step_url(request, query={"draft": False}); P2: không có bước trước (prev là None) → trả về None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-224-BB-01` | Phân hoạch | prev: P1 (có bước trước) | self.get_prev_applicable(request) trả về prev với get_step_url trả về "/demo/submit/info/?draft=False" | get_prev_url(request) | Trả về "/demo/submit/info/?draft=False" và gọi prev.get_step_url(request, query={"draft": False}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-224-BB-02` | Phân hoạch | prev: P2 (không có bước trước) | self.get_prev_applicable(request) trả về None | get_prev_url(request) | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_224_BaseCfPStep_get_prev_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_224_BaseCfPStep_get_prev_url.py
"""V2-224 (BaseCfPStep.get_prev_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.get_prev_applicable(request) (bước trước khả dụng với request)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import BaseCfPStep

pytestmark = pytest.mark.unit

def test_v2_224_bb_01_has_prev_step_returns_step_url():
    seen = {}

    def fake_get_step_url(request, query=None):
        seen["request"] = request
        seen["query"] = query
        return "/demo/submit/info/?draft=False"

    prev_step = SimpleNamespace(get_step_url=fake_get_step_url)
    step = SimpleNamespace(get_prev_applicable=lambda req: prev_step)
    request = SimpleNamespace(path="/demo/submit/questions/")

    result = BaseCfPStep.get_prev_url(step, request)

    assert result == "/demo/submit/info/?draft=False"
    assert seen == {"request": request, "query": {"draft": False}}

def test_v2_224_bb_02_no_prev_step_returns_none():
    step = SimpleNamespace(get_prev_applicable=lambda req: None)
    request = SimpleNamespace(path="/demo/submit/info/")

    result = BaseCfPStep.get_prev_url(step, request)

    assert result is None
```
