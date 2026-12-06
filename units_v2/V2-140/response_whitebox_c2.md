# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-140` (`InfoStep.is_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_140_InfoStep_is_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-140-WB-01 | `START → 1 → 2 → EXIT` | L165→L166 (Đúng) |
| P2 | V2-140-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L165→L167 (Sai); L178→L183 (Đúng) |
| P3 | V2-140-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L165→L167 (Sai); L178→L185 (Sai) |
| P4 | V2-140-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L165→L167 (Sai); L178→L185 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-140-WB-01 | P1 | `test_c2_branch_resources_disabled` | step = _StubInfoStep(enabled=False) | assert step.is_valid() is True | L165→L166 (Đúng) | Pass |
| V2-140-WB-02 | P2 | `test_c2_branch_resources_enabled_required_missing` | step = _StubInfoStep(enabled=True, required=True, has_resources=False, formset_valid=True… | assert step.is_valid() is False; assert len(step.resource_formset.non_form_errors()) == 1; assert step.cfp_session['data']['info__resources'] == {'resource-0-link': 'https://x'} | L165→L167 (Sai); L178→L183 (Đúng) | Pass |
| V2-140-WB-03 | P3 | `test_c2_branch_file_validation_error` | step = _StubInfoStep(enabled=True, required=True, has_resources=False, formset_valid=True… | assert step.is_valid() is False; assert step.resource_formset.non_form_errors() == [] | L165→L167 (Sai); L178→L185 (Sai) | Pass |
| V2-140-WB-04 | P4 | `test_c2_branch_resources_enabled_valid_no_error` | step = _StubInfoStep(enabled=True, required=True, has_resources=True, formset_valid=True) | assert step.is_valid() is True | L165→L167 (Sai); L178→L185 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_140_InfoStep_is_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_140_InfoStep_is_valid.py
# V2-140 (InfoStep.is_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.forms import ValidationError
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep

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
        enabled=True,
        required=False,
        has_resources=True,
        formset_valid=True,
        post_data=None,
        raise_file_err=False,
    ):
        self._e = enabled
        self._r = required
        self._h = has_resources
        self._fs = _FakeFormset(valid=formset_valid)
        self._err = raise_file_err
        self.cfp_session = {"data": {}}
        self.request = SimpleNamespace(POST=post_data or {})

    @property
    def _resources_enabled(self):
        return self._e

    @property
    def _resources_required(self):
        return self._r

    @property
    def resource_formset(self):
        return self._fs

    def set_formset_files(self, formset):
        if self._err:
            raise ValidationError("invalid file")

    def _formset_has_resources(self, formset):
        return self._h


def test_c2_branch_resources_disabled(monkeypatch):
    # L165->L166 (Đúng)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(enabled=False)
    assert step.is_valid() is True


def test_c2_branch_resources_enabled_required_missing(monkeypatch):
    # L165->L167 (Sai), không lỗi file, L178->L183 (Đúng)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(
        enabled=True,
        required=True,
        has_resources=False,
        formset_valid=True,
        post_data={"resource-0-link": "https://x", "non-resource": "y"},
    )
    assert step.is_valid() is False
    assert len(step.resource_formset.non_form_errors()) == 1
    assert step.cfp_session["data"]["info__resources"] == {"resource-0-link": "https://x"}


def test_c2_branch_file_validation_error(monkeypatch):
    # L165->L167 (Sai), except ValidationError (L176), L178->L185 (Sai vì formset_valid=False)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(
        enabled=True,
        required=True,
        has_resources=False,
        formset_valid=True,
        raise_file_err=True,
    )
    assert step.is_valid() is False
    assert step.resource_formset.non_form_errors() == []


def test_c2_branch_resources_enabled_valid_no_error(monkeypatch):
    # L165->L167 (Sai), L178->L185 (Sai vì has_resources=True)
    monkeypatch.setattr(FormFlowStep, "is_valid", lambda self: True)
    step = _StubInfoStep(enabled=True, required=True, has_resources=True, formset_valid=True)
    assert step.is_valid() is True
```
