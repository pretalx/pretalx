# V2-224 · `BaseCfPStep.get_prev_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 72–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_224_BaseCfPStep_get_prev_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.get_prev_applicable(request)` (bước trước khả dụng với `request`) | P1: tồn tại bước trước (`prev` truthy) → trả về `prev.get_step_url(request, query={"draft": False})`; P2: không có bước trước (`prev` là `None`) → trả về `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-224-BB-01 | `prev`: P1 (có bước trước) | `self.get_prev_applicable(request)` trả về `prev` với `get_step_url` trả về `"/demo/submit/info/?draft=False"` | `get_prev_url(request)` | Trả về `"/demo/submit/info/?draft=False"` và gọi `prev.get_step_url(request, query={"draft": False})` | Đúng như kết quả mong đợi | Pass |
| V2-224-BB-02 | `prev`: P2 (không có bước trước) | `self.get_prev_applicable(request)` trả về `None` | `get_prev_url(request)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
