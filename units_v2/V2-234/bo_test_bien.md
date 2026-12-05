# V2-234 · `NamespacedCache.get_many` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/cache.py` (dòng 45–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_234_NamespacedCache_get_many.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``keys``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``keys`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `keys` / số phần tử trả về từ cache: 0 (biên), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-234-BVA-01 | Biên | `len(keys) = 0` (vòng lặp 0 lần) | `cache` rỗng | `ns_cache.get_many([])` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BVA-02 | Cận biên | `len(keys) = 1` (vòng lặp 1 lần) | `cache` chứa `ns:k1 -> "v1"` | `ns_cache.get_many(["k1"])` | `{"k1": "v1"}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BVA-03 | Cận biên | `len(keys) = 2` (vòng lặp 2 lần) | `cache` chứa `ns:k1 -> "v1"`, `ns:k2 -> "v2"` | `ns_cache.get_many(["k1", "k2"])` | `{"k1": "v1", "k2": "v2"}` | Đúng như kết quả mong đợi | Pass |
