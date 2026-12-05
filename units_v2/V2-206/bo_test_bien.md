# V2-206 · `SpeakerList.get_queryset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 39–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_206_SpeakerList_get_queryset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.request.GET.get("q")``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.request.GET.get("q")`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `q`: 0 (`""`), 1 (`"a"`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-206-BB-03 | Biên | `len(q) = 0` (`""`, biên dưới falsy) | `self.request.GET = {"q": ""}` | `SpeakerList.get_queryset(view)` | Không gọi `.filter`, trả về queryset gốc | Đúng như kết quả mong đợi | Pass |
| V2-206-BB-04 | Cận biên | `len(q) = 1` (`"a"`, cận biên min+1 truthy) | `self.request.GET = {"q": "a"}` | `SpeakerList.get_queryset(view)` | Gọi `.filter(effective_name__icontains="a")` và trả về queryset đã lọc | Đúng như kết quả mong đợi | Pass |
