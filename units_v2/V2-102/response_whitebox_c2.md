# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-102` (`FormFlowStep.get_form`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 157–178)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_102_FormFlowStep_get_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-102-WB-01 | `START → 1 → 3 → 4 → 7 → 8 → EXIT` | L159→L170 (Sai); L171→L174 (thoát vòng lặp) |
| P2 | V2-102-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 8 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 4 → 7 → 8 → EXIT` | L159→L170 (Sai); L171→L172 (lặp); L171→L174 (thoát vòng lặp); L172→L171 (Sai); L172→L173 (Đúng) |
| P3 | V2-102-WB-03 | `START → 1 → 2 → 8 → EXIT` | L159→L160 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-102-WB-01 | P1 | `test_c2_branch_post_loop_zero_iterations` | step, calls = _build_step('POST', {'existing': 'e'}, None, None); form = FormFlowStep.get_form(step, from_storage=False) | assert calls['form_kwargs']['files'] == {'existing': 'e'}; assert calls['annotated'] == [(form, None)] | L159→L170 (Sai); L171→L174 (thoát vòng lặp) | Pass |
| V2-102-WB-02 | P2 | `test_c2_branch_post_loop_true_and_false_conditions` | step, calls = _build_step('POST', files={'dup': 'new'}, stored_files={'keep': 'stored_kee…; FormFlowStep.get_form(step, from_storage=False) | assert calls['form_kwargs']['files'] == {'dup': 'new', 'keep': 'stored_keep'} | L159→L170 (Sai); L171→L172 (lặp); L171→L174 (thoát vòng lặp); L172→L171 (Sai); L172→L173 (Đúng) | Pass |
| V2-102-WB-03 | P3 | `test_c2_branch_get_and_from_storage_true` | step1, calls1 = _build_step('GET', {}, {'f': 'v'}, None); form1 = FormFlowStep.get_form(step1, from_storage=False); step2, calls2 = _build_step('POST', {}, {'f': 'v'}, {'a': '2'}) (+1 thiết lập) | assert calls1['form_kwargs'] == {'data': None, 'initial': {'init': True}, 'files': None, 'kw': 1}; assert calls1['annotated'] == [(form1, {'f': 'v'})]; assert calls2['form_kwargs'] == {'data': {'a': '2'}, 'initial': {},… | L159→L160 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_102_FormFlowStep_get_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_102_FormFlowStep_get_form.py
# V2-102 (FormFlowStep.get_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.cfp.flow.base import FormFlowStep


pytestmark = pytest.mark.unit


def _build_step(method, files, stored_files, form_data, cleared=()):
    calls = {"form_kwargs": None, "annotated": []}

    def form_class(**kwargs):
        calls["form_kwargs"] = kwargs
        return SimpleNamespace(kwargs=kwargs)

    step = SimpleNamespace(
        request=SimpleNamespace(method=method, POST={"a": "1"}, FILES=dict(files)),
        form_class=form_class,
        get_files=lambda: stored_files,
        get_form_data=lambda: form_data,
        get_form_initial=lambda: {"init": True},
        get_form_kwargs=lambda: {"kw": 1},
        _is_cleared=lambda k: k in cleared,
        _annotate_stored_filenames=lambda form, sf: calls["annotated"].append((form, sf)),
    )
    return step, calls


def test_c2_branch_get_and_from_storage_true():
    # Phủ L159→L160 (Đúng) với cả data=None và data có giá trị
    step1, calls1 = _build_step("GET", {}, {"f": "v"}, None)
    form1 = FormFlowStep.get_form(step1, from_storage=False)
    assert calls1["form_kwargs"] == {
        "data": None,
        "initial": {"init": True},
        "files": None,
        "kw": 1,
    }
    assert calls1["annotated"] == [(form1, {"f": "v"})]

    step2, calls2 = _build_step("POST", {}, {"f": "v"}, {"a": "2"})
    form2 = FormFlowStep.get_form(step2, from_storage=True)
    assert calls2["form_kwargs"] == {
        "data": {"a": "2"},
        "initial": {},
        "files": {"f": "v"},
        "kw": 1,
    }
    assert calls2["annotated"] == [(form2, {"f": "v"})]


def test_c2_branch_post_loop_zero_iterations():
    # Phủ L159→L170 (Sai) và L171→L174 (thoát vòng lặp 0 lần)
    step, calls = _build_step("POST", {"existing": "e"}, None, None)
    form = FormFlowStep.get_form(step, from_storage=False)
    assert calls["form_kwargs"]["files"] == {"existing": "e"}
    assert calls["annotated"] == [(form, None)]


def test_c2_branch_post_loop_true_and_false_conditions():
    # Phủ L171→L172 (lặp nhiều lần), L172→L173 (Đúng), L172→L171 (Sai: trùng key và cleared)
    step, calls = _build_step(
        "POST",
        files={"dup": "new"},
        stored_files={"keep": "stored_keep", "dup": "old", "clr": "stored_clr"},
        form_data=None,
        cleared={"clr"},
    )
    FormFlowStep.get_form(step, from_storage=False)
    assert calls["form_kwargs"]["files"] == {"dup": "new", "keep": "stored_keep"}
```
