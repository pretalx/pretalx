# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-060` (`FormSignalMixin.extra_forms`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_060_FormSignalMixin_extra_forms.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phản hồi từ signal (responses) | Số lượng phần tử (bước nhảy 1) | 1 phản hồi | 0, 1, 2 (không thể < 0) |
| Số form trong phản hồi dạng danh sách | Số lượng phần tử (bước nhảy 1) | 1 form | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đường dẫn signal (extra_forms_signal), Thuộc tính sự kiện trên request (request.event), Kiểu giá trị từng phản hồi từ signal.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đường dẫn signal (extra_forms_signal) | P1: None hoặc chuỗi rỗng "" → trả về []; P2: đường dẫn signal hợp lệ | — |
| Thuộc tính sự kiện trên request (request.event) | P1: có request.event; P2: không có request.event (sender=None) | — |
| Kiểu giá trị từng phản hồi từ signal | P1: danh sách các form → extend; P2: đối tượng form đơn truthy → append; P3: None hoặc falsy → bỏ qua; P4: ngoại lệ Exception → bỏ qua | — |
| Số phản hồi từ signal (responses) | P1: 0 phản hồi; P2: 1 phản hồi; P3: ≥ 2 phản hồi | — |
| Số form trong phản hồi dạng danh sách | P1: 0 form; P2: 1 form; P3: ≥ 2 form | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-060-BB-01` | Phân hoạch | extra_forms_signal: P1 | extra_forms_signal=None | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-02` | Phân hoạch | extra_forms_signal: P2; request.event: P1; kiểu phản hồi: P1 | send_robust trả về [(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"], sender=request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-03` | Phân hoạch | extra_forms_signal: P2; request.event: P2; kiểu phản hồi: P2 | request không có event; send_robust trả về [(r1, "single_form")] | view.extra_forms | Trả về ["single_form"], sender=None | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-04` | Phân hoạch | extra_forms_signal: P2; kiểu phản hồi: P3 | send_robust trả về [(r1, None)] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-05` | Phân hoạch | extra_forms_signal: P2; kiểu phản hồi: P4 | send_robust trả về [(r1, RuntimeError("boom")), (r2, "ok_form")] | view.extra_forms | Bỏ qua RuntimeError, trả về ["ok_form"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-06` | Biên | Số phản hồi từ signal = 0 | responses=[] | view.extra_forms | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-07` | Cận biên | Số phản hồi từ signal = 1 | responses=[(r1, "f1")] | view.extra_forms | Trả về ["f1"] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-08` | Cận biên | Số phản hồi từ signal = 2 | responses=[(r1, "f1"), (r2, "f2")] | view.extra_forms | Trả về ["f1", "f2"] (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-09` | Biên | Số form trong danh sách phản hồi = 0 | responses=[(r1, [])] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-10` | Cận biên | Số form trong danh sách phản hồi = 1 | responses=[(r1, ["f1"])] | view.extra_forms | Trả về ["f1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-11` | Cận biên | Số form trong danh sách phản hồi = 2 | responses=[(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_060_FormSignalMixin_extra_forms.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_060_FormSignalMixin_extra_forms.py
"""V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): signal.send_robust(...) responses, `signal.send_robust(...)` responses
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.extra_forms_signal, self.request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_view(signal_path, request_obj, form_kwargs=None):
    class _DummyView(FormSignalMixin):
        extra_forms_signal = signal_path

        def get_form_kwargs(self):
            return dict(form_kwargs or {})

    view = _DummyView()
    view.request = request_obj
    return view

def _patch_signal(monkeypatch, responses):
    captured = []

    def _send_robust(**kw):
        captured.append(kw)
        return list(responses)

    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda path: SimpleNamespace(send_robust=_send_robust),
    )
    return captured

def test_V2_060_BB_01_no_signal_returns_empty():
    view = _make_view(None, SimpleNamespace())
    assert view.extra_forms == []

def test_V2_060_BB_02_list_response_with_event(monkeypatch):
    captured = _patch_signal(monkeypatch, [(object(), ["f1", "f2"])])
    ev = object()
    view = _make_view("fake.signal", SimpleNamespace(event=ev), {"prefix": "p"})
    assert view.extra_forms == ["f1", "f2"]
    assert captured[0]["sender"] is ev
    assert captured[0]["prefix"] == "p"

def test_V2_060_BB_03_single_form_without_event(monkeypatch):
    captured = _patch_signal(monkeypatch, [(object(), "single_form")])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == ["single_form"]
    assert captured[0]["sender"] is None

def test_V2_060_BB_04_none_response_ignored(monkeypatch):
    _patch_signal(monkeypatch, [(object(), None)])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == []

def test_V2_060_BB_05_exception_response_ignored(monkeypatch):
    _patch_signal(monkeypatch, [(object(), RuntimeError("boom")), (object(), "ok_form")])
    view = _make_view("fake.signal", SimpleNamespace())
    assert view.extra_forms == ["ok_form"]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run(monkeypatch, responses):
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda path: SimpleNamespace(send_robust=lambda **kw: list(responses)),
    )

    class _DummyView(FormSignalMixin):
        extra_forms_signal = "fake.signal"

        def get_form_kwargs(self):
            return {}

    view = _DummyView()
    view.request = SimpleNamespace()
    return view.extra_forms

def test_V2_060_BB_06_responses_len_0(monkeypatch):
    assert _run(monkeypatch, []) == []

def test_V2_060_BB_07_responses_len_1(monkeypatch):
    assert _run(monkeypatch, [(object(), "f1")]) == ["f1"]

def test_V2_060_BB_08_responses_len_2(monkeypatch):
    assert _run(monkeypatch, [(object(), "f1"), (object(), "f2")]) == ["f1", "f2"]

def test_V2_060_BB_09_response_list_len_0(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == []

def test_V2_060_BB_10_response_list_len_1(monkeypatch):
    assert _run(monkeypatch, [(object(), ["f1"])]) == ["f1"]

def test_V2_060_BB_11_response_list_len_2(monkeypatch):
    assert _run(monkeypatch, [(object(), ["f1", "f2"])]) == ["f1", "f2"]
```
