# Bộ kiểm thử Hộp đen hợp nhất — V2-175 (`QuestionView.post`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_175_QuestionView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `request.POST.get("order")` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng `pk` trong `order`: 0 (`""`), 1 (`"10"`), 2 (`"20,10"`).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.POST.get("order")` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng `pk` trong `order`: 0 (`""`), 1 (`"10"`), 2 (`"20,10"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-175-BB-01` | Phân hoạch yếu | order: P1 (nhiều pk hợp lệ) | self.object.options có các option pk=10, 20; self.get trả về HTTP 200 | request.POST={"order": "20,10"} | opt20.position=0, opt10.position=1, đều gọi save(update_fields=["position"]); trả về response của self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-02` | Phân hoạch yếu | order: P2 (thiếu key order) | self.object.options có option pk=10 | request.POST={} | Trả về HttpResponseBadRequest (status 400, nội dung "Missing order parameter"); không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-03` | Phân hoạch yếu | order: P2 (chuỗi rỗng) | self.object.options có option pk=10 | request.POST={"order": ""} | Trả về HttpResponseBadRequest (status 400, nội dung "Missing order parameter"); không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-04` | Phân hoạch yếu | order: P3 (pk không tồn tại) | self.object.options chỉ có option pk=10 | request.POST={"order": "10,999"} | Ném Http404 khi xử lý pk="999" | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-05` | Biên | số pk trong order = 0 (chuỗi rỗng "", min=0) | self.object.options có option pk=1, 2 | request.POST={"order": ""} | HttpResponseBadRequest (400, "Missing order parameter"), không lưu option nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-06` | Cận biên | số pk trong order = 1 (min+1) | self.object.options có option pk=1 | request.POST={"order": "1"} | opt1.position=0, gọi save(update_fields=["position"]) 1 lần, trả về self.get(...) | Đúng như kết quả mong đợi | **Pass** |
| `V2-175-BB-07` | Cận biên | số pk trong order = 2 (min+2) | self.object.options có option pk=1, 2 | request.POST={"order": "2,1"} | opt2.position=0, opt1.position=1, đều gọi save(update_fields=["position"]), trả về self.get(...) | Đúng như kết quả mong đợi | **Pass** |
