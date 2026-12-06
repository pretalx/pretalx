# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-046` (`InfoStep.get_resource_formset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 106–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_046_InfoStep_get_resource_formset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-046-WB-01 | `START → 1 → 2 → EXIT` | L107→L108 (Đúng) |
| P2 | V2-046-WB-02 | `START → 1 → 3 → 4 → 5 → 8 → EXIT` | L107→L109 (Sai); L113→L115 (Đúng); L116→L119 (thoát vòng lặp) |
| P3 | V2-046-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 8 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 7 → 5 → 8 → EXIT` | L107→L109 (Sai); L113→L115 (Đúng); L116→L117 (lặp); L116→L119 (thoát vòng lặp); L117→L116 (Sai); L117→L118 (Đúng) |
| P4 | V2-046-WB-04 | `START → 1 → 3 → 9 → 10 → EXIT` | L107→L109 (Sai); L113→L125 (Sai); L126→L127 (Đúng) |
| P5 | V2-046-WB-05 | `START → 1 → 3 → 9 → 11 → EXIT` | L107→L109 (Sai); L113→L125 (Sai); L126→L132 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-046-WB-01 | P1 | `test_c2_disabled_returns_none` | _patch_deps(monkeypatch); step = SimpleNamespace(_resources_enabled=False) | assert InfoStep.get_resource_formset(step, submission=None) is None | L107→L108 (Đúng) | Pass |
| V2-046-WB-02 | P2 | `test_c2_post_loop_0_items` | none_qs = _patch_deps(monkeypatch); step = SimpleNamespace(_resources_enabled=True, request=SimpleNamespace(method='POST', PO…; fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False) | assert fs.queryset is none_qs; assert fs.files == {'a': 'u1'} | L107→L109 (Sai); L113→L115 (Đúng); L116→L119 (thoát vòng lặp) | Pass |
| V2-046-WB-03 | P3 | `test_c2_post_loop_both_key_present_and_absent` | _patch_deps(monkeypatch); sub_qs = object(); submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs)) (+2 thiết lập) | assert fs.queryset is sub_qs; assert fs.files == {'dup': 'new', 'missing': 'restored'} | L107→L109 (Sai); L113→L115 (Đúng); L116→L117 (lặp); L116→L119 (thoát vòng lặp); L117→L116 (Sai); L117→L118 (Đúng) | Pass |
| V2-046-WB-04 | P4 | `test_c2_non_post_with_stored_data` | _patch_deps(monkeypatch); step = SimpleNamespace(_resources_enabled=True, request=SimpleNamespace(method='POST', PO…; fs = InfoStep.get_resource_formset(step, submission=None, from_storage=True) | assert fs.data['field'] == 'val'; assert fs.files == {'f': 'fileobj'}; assert fs.prefix == 'resource' | L107→L109 (Sai); L113→L125 (Sai); L126→L127 (Đúng) | Pass |
| V2-046-WB-05 | P5 | `test_c2_non_post_without_stored_data` | none_qs = _patch_deps(monkeypatch); step = SimpleNamespace(_resources_enabled=True, request=SimpleNamespace(method='GET', POS…; fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False) | assert fs.queryset is none_qs; assert fs.prefix == 'resource'; assert not hasattr(fs, 'data') | L107→L109 (Sai); L113→L125 (Sai); L126→L132 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_046_InfoStep_get_resource_formset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_046_InfoStep_get_resource_formset.py
# V2-046 (InfoStep.get_resource_formset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep

pytestmark = pytest.mark.unit


def _patch_deps(monkeypatch):
    none_qs = object()
    monkeypatch.setattr(
        steps_module,
        "Resource",
        SimpleNamespace(objects=SimpleNamespace(none=lambda: none_qs)),
    )
    monkeypatch.setattr(
        steps_module,
        "modelformset_factory",
        lambda *args, **kwargs: (lambda **kw: SimpleNamespace(**kw)),
    )
    return none_qs


def test_c2_disabled_returns_none(monkeypatch):
    # L107->L108 (True)
    _patch_deps(monkeypatch)
    step = SimpleNamespace(_resources_enabled=False)
    assert InfoStep.get_resource_formset(step, submission=None) is None


def test_c2_post_loop_0_items(monkeypatch):
    # L107->L109 (False), L113->L115 (True), L116->L119 (0 iter)
    none_qs = _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={"x": "1"}, FILES={"a": "u1"}),
        _get_stored_resource_files=lambda: {},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.queryset is none_qs
    assert fs.files == {"a": "u1"}


def test_c2_post_loop_both_key_present_and_absent(monkeypatch):
    # L107->L109 (False), L113->L115 (True), L116->L117 (2 iters), L117->L116 (False), L117->L118 (True), L116->L119 (exit)
    _patch_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={"x": "1"}, FILES={"dup": "new"}),
        _get_stored_resource_files=lambda: {"dup": "old", "missing": "restored"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=False)
    assert fs.queryset is sub_qs
    assert fs.files == {"dup": "new", "missing": "restored"}


def test_c2_non_post_with_stored_data(monkeypatch):
    # L107->L109 (False), L113->L125 (False), L126->L127 (True)
    _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="POST", POST={}, FILES={}),
        cfp_session={"data": {"info__resources": {"field": "val"}}},
        get_files=lambda: {"f": "fileobj"},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=True)
    assert fs.data["field"] == "val"
    assert fs.files == {"f": "fileobj"}
    assert fs.prefix == "resource"


def test_c2_non_post_without_stored_data(monkeypatch):
    # L107->L109 (False), L113->L125 (False), L126->L132 (False)
    none_qs = _patch_deps(monkeypatch)
    step = SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method="GET", POST={}, FILES={}),
        cfp_session={},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.queryset is none_qs
    assert fs.prefix == "resource"
    assert not hasattr(fs, "data")
```
