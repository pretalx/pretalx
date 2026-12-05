# V2-028 · `UploadView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_028_UploadView_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-028-BB-09 | Cận biên | `file_obj.size = limit - 1` (`999`) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 999` | `Response({"id": "file:..."}, status=201)` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-10 | Biên | `file_obj.size = limit` (`1000`, max hợp lệ) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 1000` | `Response({"id": "file:..."}, status=201)` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-11 | Cận biên | `file_obj.size = limit + 1` (`1001`, vượt giới hạn) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 1001` | Raise `ValidationError` (cảnh báo kích thước) | Đúng như kết quả mong đợi | Pass |
