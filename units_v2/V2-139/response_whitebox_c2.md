# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-139` (`FormFlowStep.get_files`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_139_FormFlowStep_get_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-139-WB-01 | `START → 1 → 2 → 5 → 7 → EXIT` | L245→L257 (thoát vòng lặp); L257→L260 (Sai) |
| P2 | V2-139-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → 7 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) |
| P3 | V2-139-WB-03 | `START → 1 → 2 → 3 → 2 → 5 → 6 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → 6 → 7 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-139-WB-01 | P1 | `test_c2_loop_zero_iterations_and_no_dropped` | step = SimpleNamespace(identifier='info', cfp_session={'files': {}}, file_storage=SimpleN… | assert FormFlowStep.get_files(step) is None; assert 'info' not in step.cfp_session['files'] | L245→L257 (thoát vòng lặp); L257→L260 (Sai) | Pass |
| V2-139-WB-02 | P2 | `test_c2_loop_one_iteration_valid_no_dropped` | original = {'f1': {'tmp_name': 't1', 'name': 'a.txt', 'size': 3}}; step = SimpleNamespace(identifier='info', cfp_session={'files': {'info': original}}, file…; res = FormFlowStep.get_files(step) | assert isinstance(res['f1'], UploadedFile); assert step.cfp_session['files']['info'] is original | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) | Pass |
| V2-139-WB-03 | P3 | `test_c2_loop_two_iterations_with_file_not_found_and_dropped_true` | step = SimpleNamespace(identifier='info', cfp_session={'files': {'info': {'keep': {'tmp_n…; res = FormFlowStep.get_files(step) | assert list(res.keys()) == ['keep']; assert list(step.cfp_session['files']['info'].keys()) == ['keep'] | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_139_FormFlowStep_get_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_139_FormFlowStep_get_files.py
# V2-139 (FormFlowStep.get_files) — Bộ test Hộp trắng (C2)
from io import BytesIO
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import UploadedFile
from pretalx.cfp.flow.base import FormFlowStep

pytestmark = pytest.mark.unit


def test_c2_loop_zero_iterations_and_no_dropped():
    # Phủ nhánh: L245->L257 (thoát vòng lặp 0 lần), L257->L260 (dropped Sai), return None
    step = SimpleNamespace(
        identifier="info",
        cfp_session={"files": {}},
        file_storage=SimpleNamespace(open=lambda name: BytesIO(b"")),
    )
    assert FormFlowStep.get_files(step) is None
    assert "info" not in step.cfp_session["files"]


def test_c2_loop_one_iteration_valid_no_dropped():
    # Phủ nhánh: L245->L246 (lặp 1 lần), không lỗi, L257->L260 (dropped Sai)
    original = {"f1": {"tmp_name": "t1", "name": "a.txt", "size": 3}}
    step = SimpleNamespace(
        identifier="info",
        cfp_session={"files": {"info": original}},
        file_storage=SimpleNamespace(open=lambda name: BytesIO(b"abc")),
    )
    res = FormFlowStep.get_files(step)
    assert isinstance(res["f1"], UploadedFile)
    assert step.cfp_session["files"]["info"] is original


def test_c2_loop_two_iterations_with_file_not_found_and_dropped_true():
    # Phủ nhánh: L245->L246 (lặp 2 lần), except FileNotFoundError, L257->L258 (dropped Đúng)
    def _open(name):
        if name == "t_gone":
            raise FileNotFoundError(name)
        return BytesIO(b"ok")

    step = SimpleNamespace(
        identifier="info",
        cfp_session={
            "files": {
                "info": {
                    "keep": {"tmp_name": "t_ok", "name": "k.txt", "size": 2},
                    "gone": {"tmp_name": "t_gone", "name": "g.txt", "size": 2},
                }
            }
        },
        file_storage=SimpleNamespace(open=_open),
    )
    res = FormFlowStep.get_files(step)
    assert list(res.keys()) == ["keep"]
    assert list(step.cfp_session["files"]["info"].keys()) == ["keep"]
```
