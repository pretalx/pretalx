# U268 · `PretalxAdminEmailHandler.emit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/exceptions.py` (dòng 110–114)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U268_PretalxAdminEmailHandler_emit.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U268-BB-03 | Biên | request.path: P2 / path='/500' | mock super().emit | record.request.path='/500' | Trả về None; super().emit không được gọi | Đúng như kết quả mong đợi | Pass |
| U268-BB-04 | Cận biên | request.path: P1 / path='/500/' | mock super().emit | record.request.path='/500/' | super().emit được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| U268-BB-05 | Cận biên | request.path: P1 / path='/50' | mock super().emit | record.request.path='/50' | super().emit được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
