# Bộ kiểm thử Hộp đen hợp nhất — V2-139 (`FormFlowStep.get_files`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_139_FormFlowStep_get_files.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.cfp_session["files"][self.identifier]` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số mục `len(saved_files)` = 0 (biên dưới), 1 (cận biên), 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.file_storage.open(tmp_name)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cfp_session["files"][self.identifier]` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có khóa identifier hoặc {} → trả về None; P2: có ≥1 mục hợp lệ {field: {"tmp_name": ..., ...}} | P3: mục thiếu khóa "tmp_name" → KeyError | số mục `len(saved_files)` = 0 (biên dưới), 1 (cận biên), 2 (cận biên) |
| `self.file_storage.open(tmp_name)` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: mở thành công mọi file → trả về dict[str, UploadedFile]; P2: một phần file ném FileNotFoundError → trả về các file còn lại & dọn session; P3: mọi file ném FileNotFoundError → trả về None & dọn session thành {} | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-139-BB-01` | Phân hoạch | saved_files: P1 (chưa có khóa identifier) | cfp_session={"files": {}}, identifier="info" | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"] vẫn là {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-02` | Phân hoạch | saved_files: P2; file_storage.open: P1 (tất cả mở thành công) | saved_files={"avatar": {"tmp_name": "tmp1", "name": "a.png", "content_type": "image/png", "size": 4}}, open("tmp1") trả về BytesIO(b"data") | FormFlowStep.get_files(step) | Trả về {"avatar": UploadedFile(name="a.png", size=4)}; "tmp_name" vẫn còn trong saved_files["avatar"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-03` | Phân hoạch | saved_files: P2; file_storage.open: P2 (1 thành công, 1 FileNotFoundError) | saved_files gồm "ok" (tmp_ok) và "missing" (tmp_miss); open("tmp_miss") ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về dict chỉ chứa "ok"; cfp_session["files"]["info"] chỉ còn khóa "ok" | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-04` | Phân hoạch | saved_files: P2; file_storage.open: P3 (tất cả FileNotFoundError) | saved_files có "missing" (tmp_miss); open ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"]["info"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-05` | Phân hoạch | saved_files: P3 (thiếu khóa "tmp_name") | saved_files={"broken": {"name": "x.txt"}} | FormFlowStep.get_files(step) | Ném KeyError("tmp_name") | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-06` | Biên | len(saved_files) = 0 (min, vòng lặp 0 lần) | cfp_session={"files": {"info": {}}} | FormFlowStep.get_files(step) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-07` | Cận biên | len(saved_files) = 1 (min+1, vòng lặp 1 lần, hợp lệ) | saved_files có 1 mục "f1" mở thành công | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa khóa "f1" (UploadedFile) | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-08` | Cận biên | len(saved_files) = 2 (min+2, vòng lặp 2 lần, 1 hợp lệ + 1 mất) | saved_files có 2 mục "f1" (tồn tại) và "f2" (FileNotFoundError) | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa "f1"; cfp_session["files"]["info"] còn 1 khóa "f1" | Đúng như kết quả mong đợi | **Pass** |
