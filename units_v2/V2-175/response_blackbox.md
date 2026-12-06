# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-175` (`QuestionView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_175_QuestionView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số mã lựa chọn trong tham số order | Số lượng phần tử (bước nhảy 1) | 2 mã lựa chọn | 0 mã (chuỗi rỗng "", không thể < 0), 1 mã ("1"), 2 mã ("2,1") |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách lựa chọn của câu hỏi (`self.object.options`), Tham số vị trí bổ sung (`*args`), Tham số từ khóa bổ sung (`**kwargs`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số thứ tự gửi lên (request.POST["order"]) | P1: chuỗi các mã lựa chọn cách nhau bởi dấu phẩy, đều tồn tại trong self.object.options → cập nhật vị trí và gọi self.get | P2: thiếu khóa order hoặc chuỗi rỗng "" → trả về HTTP 400 (HttpResponseBadRequest); P3: chứa mã không tồn tại trong self.object.options → ném Http404 |
| Danh sách lựa chọn của câu hỏi (self.object.options) | P1: chứa đầy đủ các mã lựa chọn có trong tham số order | P2: thiếu ít nhất một mã có trong tham số order → ném Http404 |
| Tham số vị trí bổ sung (*args) | P1: rỗng hoặc có đối số vị trí → chuyển tiếp nguyên vẹn sang self.get | Không có |
| Tham số từ khóa bổ sung (**kwargs) | P1: rỗng hoặc có cặp khóa → chuyển tiếp nguyên vẹn sang self.get | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-175-BB-01` | Phân hoạch yếu | order: P1 (nhiều pk hợp lệ); options: P1; *args/**kwargs: P1 | self.object.options có các option pk=10, 20; self.get trả về HTTP 200 | request.POST={"order": "20,10"}, "arg1", kw="val" | opt20.position=0, opt10.position=1, đều gọi save(update_fields=["position"]); trả về response của self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-02` | Phân hoạch yếu | order: P2 (thiếu key order) | self.object.options có option pk=10 | request.POST={} | Trả về HttpResponseBadRequest (status 400, nội dung "Missing order parameter"); không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-03` | Phân hoạch yếu | order: P2 (chuỗi rỗng) | self.object.options có option pk=10 | request.POST={"order": ""} | Trả về HttpResponseBadRequest (status 400, nội dung "Missing order parameter"); không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-04` | Phân hoạch yếu | order: P3 (pk không tồn tại); options: P2 | self.object.options chỉ có option pk=10 | request.POST={"order": "10,999"} | Ném Http404 khi xử lý pk="999" | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-05` | Biên | số pk trong order = 0 (chuỗi rỗng "", min=0) | self.object.options có option pk=1, 2 | request.POST={"order": ""} | HttpResponseBadRequest (400, "Missing order parameter"), không lưu option nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-06` | Cận biên | số pk trong order = 1 (min+1) | self.object.options có option pk=1 | request.POST={"order": "1"} | opt1.position=0, gọi save(update_fields=["position"]) 1 lần, trả về self.get(...) | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-07` | Cận biên | số pk trong order = 2 (min+2) | self.object.options có option pk=1, 2 | request.POST={"order": "2,1"} | opt2.position=0, opt1.position=1, đều gọi save(update_fields=["position"]), trả về self.get(...) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_175_QuestionView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_175_QuestionView_post.py
"""V2-175 (QuestionView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.POST.get("order")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.http import Http404, HttpResponse, HttpResponseBadRequest
from pretalx.orga.views import cfp
from pretalx.orga.views.cfp import QuestionView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_option(pk):
    opt = SimpleNamespace(pk=str(pk), position=None, save=MagicMock())
    return opt

def _make_view(options_map):
    get_resp = HttpResponse("ok")
    view = SimpleNamespace(
        object=SimpleNamespace(options=options_map),
        get=MagicMock(return_value=get_resp),
    )
    return view, get_resp

def _stub_get_object_or_404(monkeypatch):
    def fake_get_object_or_404(qs, pk):
        if str(pk) not in qs:
            raise Http404(f"Option {pk} not found")
        return qs[str(pk)]

    monkeypatch.setattr(cfp, "get_object_or_404", fake_get_object_or_404)

def test_V2_175_BB_01_valid_order_updates_positions_and_calls_get(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10, opt20 = _make_option(10), _make_option(20)
    view, expected_resp = _make_view({"10": opt10, "20": opt20})
    request = SimpleNamespace(POST={"order": "20,10"})

    resp = QuestionView.post(view, request, "arg1", kw="val")

    assert resp is expected_resp
    assert opt20.position == 0
    assert opt10.position == 1
    opt20.save.assert_called_once_with(update_fields=["position"])
    opt10.save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request, "arg1", kw="val")

def test_V2_175_BB_02_missing_order_returns_bad_request(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Missing order parameter"
    view.get.assert_not_called()

def test_V2_175_BB_03_empty_order_returns_bad_request(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={"order": ""})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Missing order parameter"
    view.get.assert_not_called()

def test_V2_175_BB_04_unknown_pk_raises_http404(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={"order": "10,999"})

    with pytest.raises(Http404):
        QuestionView.post(view, request)

    assert opt10.position == 0
    view.get.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup(monkeypatch, pks):
    options = {str(pk): SimpleNamespace(pk=str(pk), position=None, save=MagicMock()) for pk in pks}

    def fake_get_object_or_404(qs, pk):
        if str(pk) not in qs:
            raise Http404
        return qs[str(pk)]

    monkeypatch.setattr(cfp, "get_object_or_404", fake_get_object_or_404)
    resp_ok = HttpResponse("ok")
    view = SimpleNamespace(object=SimpleNamespace(options=options), get=MagicMock(return_value=resp_ok))
    return view, options, resp_ok

def test_V2_175_BB_05_boundary_zero_items(monkeypatch):
    view, options, _ = _setup(monkeypatch, [1, 2])
    request = SimpleNamespace(POST={"order": ""})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    options["1"].save.assert_not_called()
    options["2"].save.assert_not_called()
    view.get.assert_not_called()

def test_V2_175_BB_06_near_boundary_one_item(monkeypatch):
    view, options, resp_ok = _setup(monkeypatch, [1])
    request = SimpleNamespace(POST={"order": "1"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["1"].position == 0
    options["1"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)

def test_V2_175_BB_07_near_boundary_two_items(monkeypatch):
    view, options, resp_ok = _setup(monkeypatch, [1, 2])
    request = SimpleNamespace(POST={"order": "2,1"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["2"].position == 0
    assert options["1"].position == 1
    options["2"].save.assert_called_once_with(update_fields=["position"])
    options["1"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)
```
