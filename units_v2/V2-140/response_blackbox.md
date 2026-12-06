# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-140` (`InfoStep.is_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_140_InfoStep_is_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Dữ liệu gửi lên (self.request.POST) | Số lượng phần tử (bước nhảy 1) | 3 khóa | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tính hợp lệ biểu mẫu cha (super().is_valid()), Cờ bật tài nguyên (self._resources_enabled), Tính hợp lệ formset tài nguyên (self.resource_formset.is_valid()), Xử lý tệp formset (self.set_formset_files), Cờ bắt buộc tài nguyên (self._resources_required), Trạng thái đã có tài nguyên (self._formset_has_resources).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tính hợp lệ biểu mẫu cha (super().is_valid()) | P1: hợp lệ (True); P2: không hợp lệ (False) | Không áp dụng |
| Cờ bật tài nguyên (self._resources_enabled) | P1: tắt (False → trả về form_valid ngay); P2: bật (True → kiểm tra formset tài nguyên) | Không áp dụng |
| Tính hợp lệ formset tài nguyên (self.resource_formset.is_valid()) | P1: hợp lệ (True); P2: không hợp lệ (False) | Không áp dụng |
| Dữ liệu gửi lên (self.request.POST) | P1: không có khóa "resource-"; P2: có khóa "resource-" lẫn khóa khác → chỉ lưu khóa "resource-" | Không áp dụng |
| Xử lý tệp formset (self.set_formset_files) | P1: chạy bình thường; P2: ném ValidationError → formset_valid = False | Không áp dụng |
| Cờ bắt buộc tài nguyên (self._resources_required) | P1: không bắt buộc (False); P2: bắt buộc (True) | Không áp dụng |
| Trạng thái đã có tài nguyên (self._formset_has_resources) | P1: đã có tài nguyên (True); P2: chưa có tài nguyên (False) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-140-BB-01` | Phân hoạch | _resources_enabled: P1 (False); super().is_valid(): P1 (True) | super().is_valid()=True, _resources_enabled=False | step.is_valid() | Trả về True; không ghi cfp_session["data"]["info__resources"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-02` | Phân hoạch | _resources_enabled: P1 (False); super().is_valid(): P2 (False) | super().is_valid()=False, _resources_enabled=False | step.is_valid() | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-03` | Phân hoạch | _resources_enabled: P2; resource_formset.is_valid(): P1; request.POST: P2; set_formset_files: P1; _resources_required: P2; _formset_has_resources: P1 | form_valid=True, formset_valid=True, POST={"resource-0-link": "https://a", "title": "x"}, required=True, has_resources=True | step.is_valid() | Trả về True; info__resources == {"resource-0-link": "https://a"}; non_form_errors rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-04` | Phân hoạch | set_formset_files: P2 (ValidationError) | form_valid=True, formset_valid=True, set_formset_files ném ValidationError("bad"), required=True, has_resources=False | step.is_valid() | Trả về False; không thêm lỗi "Please add at least one resource." | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-05` | Phân hoạch | _resources_required: P2 (True); _formset_has_resources: P2 (False) | form_valid=True, formset_valid=True, required=True, has_resources=False | step.is_valid() | Trả về False; non_form_errors chứa "Please add at least one resource." | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-06` | Phân hoạch | super().is_valid(): P2 (False); resource_formset.is_valid(): P1; _resources_required: P1 (False) | form_valid=False, formset_valid=True, required=False | step.is_valid() | Trả về False (False and True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-07` | Biên | len(request.POST) = 0 (min, vòng lặp lọc 0 phần tử) | _resources_enabled=True, POST={}, form_valid=True, formset_valid=True, required=False | step.is_valid() | Trả về True; cfp_session["data"]["info__resources"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-08` | Cận biên | len(request.POST) = 1 (min+1, 1 khóa "resource-0-desc") | _resources_enabled=True, POST={"resource-0-desc": "slides"}, required=False | step.is_valid() | Trả về True; info__resources == {"resource-0-desc": "slides"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-09` | Cận biên | len(request.POST) = 2 (min+2, 1 khóa "resource-" + 1 khóa khác) | _resources_enabled=True, POST={"resource-0-desc": "slides", "other": "ignore"}, required=False | step.is_valid() | Trả về True; info__resources == {"resource-0-desc": "slides"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-10` | Phân hoạch | resource_formset.is_valid(): P2 (False); _resources_required: P2 (True); _formset_has_resources: P2 (False) | form_valid=True, formset_valid=False, required=True, has_resources=False | step.is_valid() | Trả về False; không thêm lỗi "Please add at least one resource." | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_140_InfoStep_is_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_140_InfoStep_is_valid.py
"""V2-140 (InfoStep.is_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.request.POST
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): super().is_valid(), self._resources_enabled, self.resource_formset.is_valid(), self.set_formset_files, self._resources_required, self._formset_has_resources
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.forms import ValidationError
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _FakeFormset:
    def __init__(self, valid=True):
        self._valid = valid
        self._errors = []

    def is_valid(self):
        return self._valid

    def non_form_errors(self):
        return self._errors

class _StubInfoStep(InfoStep):
    def __init__(
        self,
        *,
        resources_enabled=True,
        resources_required=False,
        has_resources=True,
        formset=None,
        post_data=None,
        set_files_error=None,
    ):
        self._stub_resources_enabled = resources_enabled
        self._stub_resources_required = resources_required
        self._stub_has_resources = has_resources
        self._stub_formset = formset or _FakeFormset(valid=True)
        self._stub_set_files_error = set_files_error
        self.cfp_session = {"data": {}}
        self.request = SimpleNamespace(POST=post_data if post_data is not None else {})

    @property
    def _resources_enabled(self):
        return self._stub_resources_enabled

    @property
    def _resources_required(self):
        return self._stub_resources_required

    @property
    def resource_formset(self):
        return self._stub_formset

    def set_formset_files(self, formset):
        if self._stub_set_files_error:
            raise self._stub_set_files_error

    def _formset_has_resources(self, formset):
        return self._stub_has_resources

def test_V2_140_BB_01_resources_disabled_form_valid(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(resources_enabled=False)
    assert step.is_valid() is True
    assert "info__resources" not in step.cfp_session["data"]

def test_V2_140_BB_02_resources_disabled_form_invalid(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: False)
    step = _StubInfoStep(resources_enabled=False)
    assert step.is_valid() is False

def test_V2_140_BB_03_resources_enabled_all_valid(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    formset = _FakeFormset(valid=True)
    step = _StubInfoStep(
        resources_enabled=True,
        resources_required=True,
        has_resources=True,
        formset=formset,
        post_data={"resource-0-link": "https://a", "title": "x"},
    )
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-link": "https://a"}
    assert formset.non_form_errors() == []

def test_V2_140_BB_04_set_formset_files_raises_validation_error(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    formset = _FakeFormset(valid=True)
    step = _StubInfoStep(
        resources_enabled=True,
        resources_required=True,
        has_resources=False,
        formset=formset,
        set_files_error=ValidationError("bad"),
    )
    assert step.is_valid() is False
    assert formset.non_form_errors() == []

def test_V2_140_BB_05_resources_required_but_missing(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    formset = _FakeFormset(valid=True)
    step = _StubInfoStep(
        resources_enabled=True,
        resources_required=True,
        has_resources=False,
        formset=formset,
    )
    assert step.is_valid() is False
    assert [str(e) for e in formset.non_form_errors()] == [
        "Please add at least one resource."
    ]

def test_V2_140_BB_06_super_invalid_formset_valid(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: False)
    step = _StubInfoStep(
        resources_enabled=True,
        resources_required=False,
        formset=_FakeFormset(valid=True),
    )
    assert step.is_valid() is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _FakeFormset_bva:
    def is_valid(self):
        return True

    def non_form_errors(self):
        return []

class _StubInfoStep_bva(InfoStep):
    def __init__(self, post_data):
        self.cfp_session = {"data": {}}
        self.request = SimpleNamespace(POST=post_data)

    @property
    def _resources_enabled(self):
        return True

    @property
    def _resources_required(self):
        return False

    @property
    def resource_formset(self):
        return _FakeFormset_bva()

    def set_formset_files(self, formset):
        return None

    def _formset_has_resources(self, formset):
        return True

def test_V2_140_BB_07_boundary_zero_post_items(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep_bva({})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {}

def test_V2_140_BB_08_near_boundary_one_post_item(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep_bva({"resource-0-desc": "slides"})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-desc": "slides"}

def test_V2_140_BB_09_near_boundary_two_post_items(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep_bva({"resource-0-desc": "slides", "other": "ignore"})
    assert step.is_valid() is True
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-desc": "slides"}

def test_V2_140_BB_10_formset_invalid_returns_false(monkeypatch):
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    formset = _FakeFormset(valid=False)
    step = _StubInfoStep(
        resources_enabled=True,
        resources_required=True,
        has_resources=False,
        formset=formset,
    )
    assert step.is_valid() is False
    assert formset.non_form_errors() == []
```
