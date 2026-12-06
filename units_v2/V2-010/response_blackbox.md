# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-010` (`LogMixin.log_action`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_010_LogMixin_log_action.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số trường thay đổi của bản ghi | Số lượng phần tử (bước nhảy 1) | 2 trường thay đổi | 0 trường thay đổi (biên rỗng, không thể < 0), 1 trường thay đổi (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái lưu bản ghi, Khóa chính của đối tượng, Chuỗi hành động, Dữ liệu ghi nhật ký, Người thực hiện, Cờ hành động ban tổ chức, Đối tượng đích ghi nhật ký.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái lưu bản ghi (_state.adding) | P1: Đã lưu trong cơ sở dữ liệu (False) | I1: Chưa lưu (True nên trả về None) |
| Khóa chính của đối tượng (pk) | P1: Số nguyên (int) | I1: Không phải số nguyên (chuỗi hoặc None nên trả về None) |
| Chuỗi hành động (action) | P1: Tên hành động đầy đủ ('pretalx.x.y'); P2: Bắt đầu bằng '.' khi có log_prefix | I1: Bắt đầu bằng '.' khi log_prefix là None |
| Số trường thay đổi của bản ghi | P1: Không truyền dữ liệu so sánh (cả old_data và new_data đều None); P2: Có ít nhất 1 trường thay đổi; P3: Không có trường thay đổi (0 trường) | — |
| Dữ liệu ghi nhật ký (data) | P1: None hoặc dict rỗng; P2: Từ điển thường; P3: Từ điển chứa khóa nhạy cảm (che thành '********') | I1: Không phải từ điển (gây TypeError) |
| Người thực hiện (person) | P1: Không truyền (None); P2: Truyền đối tượng người dùng | — |
| Cờ hành động ban tổ chức (orga) | P1: Tắt (False); P2: Bật (True) | — |
| Đối tượng đích ghi nhật ký (content_object) | P1: Mặc định (chính đối tượng gọi); P2: Truyền đối tượng khác | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-010-BB-01` | Phân hoạch | _state.adding: P1; pk: P1; action: P2; Số trường thay đổi: P1; data: P1; person: P1; orga: P1; content_object: P1 | Submission đã lưu, log_prefix='pretalx.submission' | sub.log_action('.update') | Tạo ActivityLog action_type='pretalx.submission.update', content_object=sub, person=None, data=None, is_orga_action=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-02` | Phân hoạch | _state.adding: P1; pk: P1; action: P1; Số trường thay đổi: P2; data: P2; person: P2; orga: P2; content_object: P1 | Submission đã lưu; user U | sub.log_action('pretalx.submission.update', data={'note':'x'}, old_data={'title':'A'}, new_data={'title':'B'}, person=U, orga=True) | ActivityLog action_type='pretalx.submission.update', person=U, is_orga_action=True, event=sub.event, data=={'note':'x','changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-03` | Phân hoạch | _state.adding: P1; pk: P1; action: P1; Số trường thay đổi: P1; data: P3; content_object: P2 | Submission đã lưu; Review R | d={'api_key':'abc','password':''}; sub.log_action('pretalx.review.create', data=d, content_object=R) | ActivityLog.content_object==R; ActivityLog.data=={'api_key':'********','password':''}; lưu ý dict d của caller cũng bị sửa tại chỗ [NGHI LỖI: thay đổi đối số đầu vào của caller] | Fail (NGHI LỖI: thay đổi đối số đầu vào của caller) | **Fail** |
| `V2-010-BB-04` | Phân hoạch | _state.adding: I1 | Submission chưa lưu (_state.adding=True) | sub.log_action('pretalx.submission.create') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-05` | Phân hoạch | pk: I1 | đối tượng có pk='abc' (không int), adding=False | obj.log_action('x.y') | Trả về None; không tạo ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-06` | Phân hoạch | action: I1 | model đã lưu có log_prefix=None | obj.log_action('.update') | Trả về None; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-07` | Phân hoạch | data: I1 | Submission đã lưu | sub.log_action('.update', data=['x']) | TypeError "Logged data should always be a dictionary, not <class 'list'>." | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-08` | Biên | Số trường thay đổi: 0 trường (biên rỗng); data: P1 (None) | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'A'}) | Trả về None; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-09` | Biên | Số trường thay đổi: 0 trường (biên rỗng); data: P2 | Submission đã lưu | sub.log_action('.update', data={'note':'x'}, old_data={'t':'A'}, new_data={'t':'A'}) | Tạo log với data=={'note':'x'} (không có khóa 'changes') | Đúng như kết quả mong đợi | **Pass** |
| `V2-010-BB-10` | Cận biên | Số trường thay đổi: 1 trường (cận trên biên 0) | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'B'}) | ActivityLog.data=={'changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_010_LogMixin_log_action.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_010_LogMixin_log_action.py
"""V2-010 (LogMixin.log_action) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): old_data/new_data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._state.adding / self.pk, action, data, person/orga/content_object
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.db import models

from pretalx.common.models.mixins import LogMixin


class _DummySubmission(LogMixin):
    log_prefix = "pretalx.submission"
    _meta = SimpleNamespace(
        get_field=lambda name: models.ForeignKey("event.Event", on_delete=models.CASCADE)
        if name == "event"
        else None
    )

    def __init__(self, *, pk=1, adding=False, event_id=7):
        self.pk = pk
        self._state = SimpleNamespace(adding=adding)
        self.event_id = event_id


def _stub_activity_log_create(monkeypatch):
    created = []

    def _create(**kwargs):
        entry = SimpleNamespace(**kwargs)
        created.append(entry)
        return entry

    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects",
        SimpleNamespace(create=_create),
    )
    return created


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_010_BB_01(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update")
    assert log.action_type == "pretalx.submission.update"
    assert log.content_object == sub
    assert log.person is None
    assert log.data is None
    assert log.is_orga_action is False


def test_V2_010_BB_02(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission(pk=1, event_id=42)
    user = SimpleNamespace(pk=10, email="user@example.com")
    log = sub.log_action(
        "pretalx.submission.update",
        data={"note": "x"},
        old_data={"title": "A"},
        new_data={"title": "B"},
        person=user,
        orga=True,
    )
    assert log.action_type == "pretalx.submission.update"
    assert log.person == user
    assert log.is_orga_action is True
    assert log.event_id == sub.event_id
    assert log.data == {"note": "x", "changes": {"title": {"old": "A", "new": "B"}}}


# NGHI LỖI: thay đổi đối số đầu vào của caller
def test_V2_010_BB_03(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    review = SimpleNamespace(pk=99)
    d = {"api_key": "abc", "password": ""}
    log = sub.log_action("pretalx.review.create", data=d, content_object=review)
    assert log.content_object == review
    assert log.data == {"api_key": "********", "password": ""}
    assert d == {"api_key": "abc", "password": ""}


def test_V2_010_BB_04(monkeypatch):
    created = _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission(pk=None, adding=True)
    assert sub.log_action("pretalx.submission.create") is None
    assert len(created) == 0


def test_V2_010_BB_05():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = "abc"

    assert Dummy().log_action("x.y") is None


def test_V2_010_BB_06():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = 1
        log_prefix = None

    assert Dummy().log_action(".update") is None


def test_V2_010_BB_07():
    sub = _DummySubmission()
    with pytest.raises(
        TypeError, match="Logged data should always be a dictionary, not <class 'list'>."
    ):
        sub.log_action(".update", data=["x"])


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_010_BB_08(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    assert sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "A"}) is None


def test_V2_010_BB_09(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update", data={"note": "x"}, old_data={"t": "A"}, new_data={"t": "A"})
    assert log.data == {"note": "x"}


def test_V2_010_BB_10(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "B"})
    assert log.data == {"changes": {"title": {"old": "A", "new": "B"}}}
```
