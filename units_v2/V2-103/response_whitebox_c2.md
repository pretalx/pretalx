# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-103` (`InfoStep.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 201–216)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_103_InfoStep_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-103-WB-01 | `START → 1 → 5 → 7 → EXIT` | L204→L212 (Sai); L214→L216 (Sai) |
| P2 | V2-103-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 7 → EXIT` | L204→L205 (Đúng); L206→L212 (thoát vòng lặp); L214→L215 (Đúng) |
| P3 | V2-103-WB-03 | `START → 1 → 2 → 3 → 4 → 3 → 5 → 7 → EXIT` | L204→L205 (Đúng); L206→L207 (lặp); L206→L212 (thoát vòng lặp); L214→L216 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-103-WB-01 | P1 | `test_c2_formset_none_and_resources_disabled` | step = object.__new__(_StubInfoStep); step.resource_formset = None; step._resources_enabled = False (+1 thiết lập) | assert res == {'k': 'v', 'resource_formset': None, 'resources_enabled': False} | L204→L212 (Sai); L214→L216 (Sai) | Pass |
| V2-103-WB-02 | P2 | `test_c2_formset_empty_forms_and_resources_enabled` | step = object.__new__(_StubInfoStep); step.resource_formset = SimpleNamespace(forms=[]); step._resources_enabled = True (+2 thiết lập) | assert res['resources_enabled'] is True; assert res['force_multipart'] is True | L204→L205 (Đúng); L206→L212 (thoát vòng lặp); L214→L215 (Đúng) | Pass |
| V2-103-WB-03 | P3 | `test_c2_formset_multiple_forms_with_and_without_stored_files` | f1, f2 = (_make_form('p1'), _make_form('p2')); step = object.__new__(_StubInfoStep); step.resource_formset = SimpleNamespace(forms=[f1, f2]) (+3 thiết lập) | assert f1.fields['resource'].widget.stored_filename == 'doc.pdf'; assert f2.fields['resource'].widget.stored_filename is None; assert 'force_multipart' not in res | L204→L205 (Đúng); L206→L207 (lặp); L206→L212 (thoát vòng lặp); L214→L216 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_103_InfoStep_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_103_InfoStep_get_context_data.py
# V2-103 (InfoStep.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep
from pretalx.cfp.flow.steps import InfoStep


pytestmark = pytest.mark.unit


class _StubInfoStep(InfoStep):
    resource_formset = None
    _resources_enabled = False
    _stored = {}

    def _get_stored_resource_files(self):
        return self._stored


def _make_form(prefix):
    return SimpleNamespace(
        prefix=prefix,
        fields={"resource": SimpleNamespace(widget=SimpleNamespace(stored_filename="init"))},
    )


def test_c2_formset_none_and_resources_disabled(monkeypatch):
    # Phủ L204→L212 (Sai) và L214→L216 (Sai)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {"k": "v"})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = None
    step._resources_enabled = False
    res = step.get_context_data()
    assert res == {"k": "v", "resource_formset": None, "resources_enabled": False}


def test_c2_formset_empty_forms_and_resources_enabled(monkeypatch):
    # Phủ L204→L205 (Đúng), L206→L212 (thoát vòng lặp 0 lần), L214→L215 (Đúng)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    step = object.__new__(_StubInfoStep)
    step.resource_formset = SimpleNamespace(forms=[])
    step._resources_enabled = True
    step._stored = {}
    res = step.get_context_data()
    assert res["resources_enabled"] is True
    assert res["force_multipart"] is True


def test_c2_formset_multiple_forms_with_and_without_stored_files(monkeypatch):
    # Phủ L204→L205 (Đúng), L206→L207 (lặp 2 lần), L206→L212 (thoát sau lặp)
    monkeypatch.setattr(FormFlowStep, "get_context_data", lambda self, **kw: {})
    f1, f2 = _make_form("p1"), _make_form("p2")
    step = object.__new__(_StubInfoStep)
    step.resource_formset = SimpleNamespace(forms=[f1, f2])
    step._resources_enabled = False
    step._stored = {"p1-resource": SimpleNamespace(name="doc.pdf")}
    res = step.get_context_data()
    assert f1.fields["resource"].widget.stored_filename == "doc.pdf"
    assert f2.fields["resource"].widget.stored_filename is None
    assert "force_multipart" not in res
```
