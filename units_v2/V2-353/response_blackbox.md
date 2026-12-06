# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-353` (`SubmissionContent.object`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_353_SubmissionContent_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code) | P1: tìm thấy đối tượng → trả về đối tượng; P2: không tìm thấy (Http404) → kiểm tra self.request.path | Không có |
| Self.request.path (khi không tìm thấy đối tượng) | P1: path.rstrip("/") kết thúc bằng "/new" (có hoặc không có / cuối) → trả về None; P2: không kết thúc bằng "/new" → trả về đối tượng Http404 | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-353-BB-01` | Phân hoạch | tìm kiếm: P1 (tìm thấy) | get_object_or_404 trả về submission | kwargs={"code": "ABC123"}, path="/orga/event/e/submissions/ABC123/" | Trả về đúng đối tượng submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-02` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new/) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new/" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-03` | Phân hoạch | tìm kiếm: P2 (Http404); path: P1 (.../new không dấu / cuối) | get_object_or_404 ném Http404("not found") | kwargs={}, path="/orga/event/e/submissions/new" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-353-BB-04` | Phân hoạch | tìm kiếm: P2 (Http404); path: P2 (không kết thúc bằng "/new") | get_object_or_404 ném err = Http404("not found") | kwargs={"code": "NOPE"}, path="/orga/event/e/submissions/NOPE/" | Trả về chính đối tượng err (isinstance(result, Http404)) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_353_SubmissionContent_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_353_SubmissionContent_object.py
"""V2-353 (SubmissionContent.object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Kết quả tìm kiếm get_object_or_404(self.get_queryset(), code__iexact=code), self.request.path (khi không tìm thấy đối tượng)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404

from pretalx.orga.views import submission as submission_views

from pretalx.orga.views.submission import SubmissionContent

pytestmark = pytest.mark.unit

def test_V2_353_BB_01_found_object_returned(monkeypatch):
    sub = SimpleNamespace(pk=1, code="ABC123")
    qs = object()
    get_mock = MagicMock(return_value=sub)
    monkeypatch.setattr(submission_views, "get_object_or_404", get_mock)

    view = SubmissionContent()
    view.kwargs = {"code": "ABC123"}
    view.get_queryset = lambda: qs
    view.request = SimpleNamespace(path="/orga/event/e/submissions/ABC123/")

    assert view.object is sub
    get_mock.assert_called_once_with(qs, code__iexact="ABC123")

def test_V2_353_BB_02_http404_on_new_path_with_trailing_slash_returns_none(monkeypatch):
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("not found")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new/")

    assert view.object is None

def test_V2_353_BB_03_http404_on_new_path_without_trailing_slash_returns_none(monkeypatch):
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("not found")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new")

    assert view.object is None

def test_V2_353_BB_04_http404_on_non_new_path_returns_exception_object(monkeypatch):
    err = Http404("not found")
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=err),
    )

    view = SubmissionContent()
    view.kwargs = {"code": "NOPE"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/NOPE/")

    result = view.object
    assert result is err
    assert isinstance(result, Http404)
```
