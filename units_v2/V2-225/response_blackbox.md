# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-225` (`DedraftMixin.get_form_kwargs`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_225_DedraftMixin_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.dedraft_submission | P1: đối tượng submission truthy → chèn result[self.dedraft_key] = self.dedraft_submission; P2: None / falsy → giữ nguyên result từ lớp cha | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-225-BB-01` | Phân hoạch | self.dedraft_submission: P1 (truthy) | super().get_form_kwargs() trả về {"initial": {}}; dedraft_key = "submission"; dedraft_submission = draft_obj | view.get_form_kwargs() | {"initial": {}, "submission": draft_obj} | Đúng như kết quả mong đợi | **Pass** |
| `V2-225-BB-02` | Phân hoạch | self.dedraft_submission: P2 (None) | super().get_form_kwargs() trả về {"initial": {}}; dedraft_key = "submission"; dedraft_submission = None | view.get_form_kwargs() | {"initial": {}} (không có khóa "submission") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_225_DedraftMixin_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_225_DedraftMixin_get_form_kwargs.py
"""V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.dedraft_submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import DedraftMixin

pytestmark = pytest.mark.unit

class _BaseFormView:
    def get_form_kwargs(self):
        return {"initial": {}}

class _DedraftView(DedraftMixin, _BaseFormView):
    pass

def test_v2_225_bb_01_with_dedraft_submission_adds_key():
    draft_obj = SimpleNamespace(code="DRAFT1")
    view = _DedraftView()
    view.dedraft_key = "submission"
    view.dedraft_submission = draft_obj

    result = view.get_form_kwargs()

    assert result == {"initial": {}, "submission": draft_obj}

def test_v2_225_bb_02_without_dedraft_submission_keeps_base_kwargs():
    view = _DedraftView()
    view.dedraft_key = "submission"
    view.dedraft_submission = None

    result = view.get_form_kwargs()

    assert result == {"initial": {}}
    assert "submission" not in result
```
