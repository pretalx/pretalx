# V2-175 · `QuestionView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 464–473)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_175_QuestionView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``request.POST.get("order")``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``request.POST.get("order")`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng `pk` trong `order`: 0 (`""`), 1 (`"10"`), 2 (`"20,10"`) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-175-BB-05 | Biên | số `pk` trong `order` = 0 (chuỗi rỗng `""`, min=0) | `self.object.options` có option `pk=1, 2` | `request.POST={"order": ""}` | `HttpResponseBadRequest` (400, `"Missing order parameter"`), không lưu option nào | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-06 | Cận biên | số `pk` trong `order` = 1 (`min+1`) | `self.object.options` có option `pk=1` | `request.POST={"order": "1"}` | `opt1.position=0`, gọi `save(update_fields=["position"])` 1 lần, trả về `self.get(...)` | Đúng như kết quả mong đợi | Pass |
| V2-175-BB-07 | Cận biên | số `pk` trong `order` = 2 (`min+2`) | `self.object.options` có option `pk=1, 2` | `request.POST={"order": "2,1"}` | `opt2.position=0`, `opt1.position=1`, đều gọi `save(update_fields=["position"])`, trả về `self.get(...)` | Đúng như kết quả mong đợi | Pass |
