# V2-139 · `FormFlowStep.get_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_139_FormFlowStep_get_files.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-139-BB-06 | Biên | `len(saved_files) = 0` (min, vòng lặp 0 lần) | `cfp_session={"files": {"info": {}}}` | `FormFlowStep.get_files(step)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-07 | Cận biên | `len(saved_files) = 1` (min+1, vòng lặp 1 lần, hợp lệ) | `saved_files` có 1 mục `"f1"` mở thành công | `FormFlowStep.get_files(step)` | Trả về dict độ dài 1 chứa khóa `"f1"` (`UploadedFile`) | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-08 | Cận biên | `len(saved_files) = 2` (min+2, vòng lặp 2 lần, 1 hợp lệ + 1 mất) | `saved_files` có 2 mục `"f1"` (tồn tại) và `"f2"` (`FileNotFoundError`) | `FormFlowStep.get_files(step)` | Trả về dict độ dài 1 chứa `"f1"`; `cfp_session["files"]["info"]` còn 1 khóa `"f1"` | Đúng như kết quả mong đợi | Pass |
