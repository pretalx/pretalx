# Bộ kiểm thử Hộp đen hợp nhất — V2-229 (`SubmissionsListView.drafts`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_229_SubmissionsListView_drafts.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Danh sách bản nháp trả về từ truy vấn` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event & self.request.user`, ``self.request.event` & `self.request.user``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.event & self.request.user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng event và user hợp lệ | không có | không có biên số – chỉ phân hoạch |
| `Danh sách bản nháp trả về từ truy vấn` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng (0 phần tử); P2: không rỗng (>= 1 phần tử) | không có | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) |
| ``self.request.event` & `self.request.user`` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-229-BB-01` | Phân hoạch | request: P1; drafts: P1 | stub Submission.all_objects.filter(...).with_cfp_page_data() trả về [] | view.drafts | Lọc với event=request.event, speakers__user=request.user, state=SubmissionStates.DRAFT; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-02` | Phân hoạch | request: P1; drafts: P2 | stub trả về [d1, d2] (có event=None) | view.drafts | Trả về [d1, d2] với d1.event is request.event và d2.event is request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-03` | Biên | len(drafts) == 0 (vòng lặp 0 lần) | stub truy vấn trả về [] | view.drafts | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-04` | Cận biên | len(drafts) == 1 (vòng lặp 1 lần) | stub truy vấn trả về [d1] | view.drafts | Trả về [d1] với d1.event is request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-229-BB-05` | Cận biên | len(drafts) == 2 (vòng lặp 2 lần) | stub truy vấn trả về [d1, d2] | view.drafts | Trả về [d1, d2] với d1.event is request.event và d2.event is request.event | Đúng như kết quả mong đợi | **Pass** |
