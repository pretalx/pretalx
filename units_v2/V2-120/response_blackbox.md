# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-120` (`ReviewSubmission.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_120_ReviewSubmission_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.qform.is_valid() | Q1: True | Q2: False (vd thiếu câu trả lời bắt buộc) |
| Self.tags_form | T1: None (event không có tag / reviewer không được tag); T2: form hợp lệ | T3: form không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-120-BB-01` | Phân hoạch | qform.is_valid: Q1; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E không có tag nào | POST hợp lệ | Review được lưu; qform.review == form.instance; Answer của Q1 gắn review được lưu; trả redirect (302) tới success url | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-02` | Phân hoạch | qform.is_valid: Q1; tags_form: T2 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag T, U là orga | POST hợp lệ, tags=[T] | Review lưu; ABC.tags chứa T; 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-03` | Phân hoạch | qform.is_valid: Q2; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); reviewer question bắt buộc Q1; E không có tag nào | POST không có câu trả lời Q1 | message error error_saving_changes; trả form_invalid (200); không tạo Review, không lưu answer | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-04` | Phân hoạch | qform.is_valid: Q1; tags_form: T3 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag, U là orga | POST trả lời Q1 đầy đủ, tags=[id không tồn tại] | message error error_saving_changes; 200; không tạo Review | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_120_ReviewSubmission_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_120_ReviewSubmission_form_valid.py
"""V2-120 (ReviewSubmission.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.qform.is_valid(), self.tags_form
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.contrib.messages.storage.fallback import FallbackStorage
from django.http import HttpResponse, HttpResponseRedirect
from django.test import RequestFactory
from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import ReviewSubmission


_rf = RequestFactory()

ERR = str(phrases.base.error_saving_changes)


def build_request(data=None, path="/"):
    request = _rf.post(path, data=data or {})
    request.session = {}
    request._messages = FallbackStorage(request)
    return request


def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


def _patch_super_method(monkeypatch, cls, method_name, replacement):
    for base in cls.__mro__[1:]:
        if method_name in base.__dict__:
            monkeypatch.setattr(base, method_name, replacement)
            return
    raise AssertionError(f"{method_name} not found in MRO of {cls.__name__}")


def _setup_view(monkeypatch, *, qform_valid, tags_valid=None):
    saved_reviews = []
    request = build_request()
    view = ReviewSubmission()
    view.request = request
    view.qform = MagicMock()
    view.qform.is_valid.return_value = qform_valid
    view.qform.review = None
    if tags_valid is None:
        view.tags_form = None
    else:
        view.tags_form = MagicMock()
        view.tags_form.is_valid.return_value = tags_valid

    def fake_super_form_valid(self, form):
        saved_reviews.append(form.instance)
        return HttpResponseRedirect("/orga/review/next/")

    def fake_super_form_invalid(self, form):
        return HttpResponse(status=200)

    _patch_super_method(monkeypatch, ReviewSubmission, "form_valid", fake_super_form_valid)
    _patch_super_method(monkeypatch, ReviewSubmission, "form_invalid", fake_super_form_invalid)
    form = SimpleNamespace(instance=SimpleNamespace(pk=1))
    return request, view, form, saved_reviews


def test_V2_120_BB_01(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=None
    )
    resp = view.form_valid(form)
    assert len(saved_reviews) == 1
    assert view.qform.review is form.instance
    view.qform.save.assert_called_once_with()
    assert resp.status_code == 302
    assert msgs(request) == []


def test_V2_120_BB_02(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=True
    )
    resp = view.form_valid(form)
    assert len(saved_reviews) == 1
    assert view.qform.review is form.instance
    view.qform.save.assert_called_once_with()
    view.tags_form.save.assert_called_once_with()
    assert resp.status_code == 302
    assert msgs(request) == []


def test_V2_120_BB_03(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=False, tags_valid=None
    )
    resp = view.form_valid(form)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert saved_reviews == []
    view.qform.save.assert_not_called()


def test_V2_120_BB_04(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=False
    )
    resp = view.form_valid(form)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert saved_reviews == []
    view.qform.save.assert_not_called()
    view.tags_form.save.assert_not_called()
```
