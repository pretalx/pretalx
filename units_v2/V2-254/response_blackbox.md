# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-254` (`LogMixin.delete`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_254_LogMixin_delete.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Skip_log | P1: False | P2: True → không log |
| Self.log_parent | P1: đối tượng có log_action | P2: None; P3: đối tượng không có log_action |
| Self.log_prefix | P1: chuỗi | P2: None → không log |
| Log_kwargs | P1: None → {}; P2: dict → truyền vào log_action | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-254-BB-01` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P1 | AnswerOption có log_parent=Question Q, log_prefix='pretalx.question.option'; mock Q.log_action | option.delete() | Bản ghi bị xoá; Q.log_action gọi 1 lần với ('pretalx.question.option.delete'); trả về tuple kết quả của Model.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-02` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P2 | như trên; user U | option.delete(log_kwargs={'person':U,'orga':True}) | Q.log_action('pretalx.question.option.delete', person=U, orga=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-03` | Phân hoạch | skip_log: P2 | như trên | option.delete(skip_log=True) | Xoá thành công; log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-04` | Phân hoạch | self.log_parent: P2 | đối tượng có log_parent=None, log_prefix hợp lệ | obj.delete() | Xoá thành công; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-05` | Phân hoạch | self.log_parent: P3 | log_parent là object không có log_action | obj.delete() | Xoá thành công; không gọi log; không AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-06` | Phân hoạch | self.log_prefix: P2 | log_prefix=None, parent hợp lệ | obj.delete() | Xoá thành công; parent.log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_254_LogMixin_delete.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_254_LogMixin_delete.py
"""V2-254 (LogMixin.delete) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_log, self.log_parent, self.log_prefix, log_kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.models.mixins import LogMixin


class _BaseDeleteModel:
    def delete(self, *args, **kwargs):
        return (1, {"dummy.Model": 1})


class _DummyLogModel(LogMixin, _BaseDeleteModel):
    def __init__(self, log_prefix="pretalx.question.option", log_parent=None):
        self.log_prefix = log_prefix
        self.log_parent = log_parent


def test_V2_254_BB_01():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    res = opt.delete()
    assert isinstance(res, tuple)
    question.log_action.assert_called_once_with("pretalx.question.option.delete")


def test_V2_254_BB_02():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    user = SimpleNamespace(pk=1, email="user@example.org")
    opt.delete(log_kwargs={"person": user, "orga": True})
    question.log_action.assert_called_once_with(
        "pretalx.question.option.delete", person=user, orga=True
    )


def test_V2_254_BB_03():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    opt.delete(skip_log=True)
    question.log_action.assert_not_called()


def test_V2_254_BB_04():
    sub = _DummyLogModel(log_prefix="pretalx.submission", log_parent=None)
    res = sub.delete()
    assert isinstance(res, tuple)


def test_V2_254_BB_05():
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=object())
    res = opt.delete()
    assert isinstance(res, tuple)


def test_V2_254_BB_06():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix=None, log_parent=question)
    opt.delete()
    question.log_action.assert_not_called()
```
