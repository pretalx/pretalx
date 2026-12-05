# V2-234 · `NamespacedCache.get_many` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/cache.py` (dòng 45–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_234_NamespacedCache_get_many.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-234-BVA-01 | Biên | `len(keys) = 0` (vòng lặp 0 lần) | `cache` rỗng | `ns_cache.get_many([])` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BVA-02 | Cận biên | `len(keys) = 1` (vòng lặp 1 lần) | `cache` chứa `ns:k1 -> "v1"` | `ns_cache.get_many(["k1"])` | `{"k1": "v1"}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BVA-03 | Cận biên | `len(keys) = 2` (vòng lặp 2 lần) | `cache` chứa `ns:k1 -> "v1"`, `ns:k2 -> "v2"` | `ns_cache.get_many(["k1", "k2"])` | `{"k1": "v1", "k2": "v2"}` | Đúng như kết quả mong đợi | Pass |
