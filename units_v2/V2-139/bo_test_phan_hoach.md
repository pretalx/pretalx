# V2-139 · `FormFlowStep.get_files` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_139_FormFlowStep_get_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.cfp_session["files"][self.identifier]``, ``self.file_storage.open(tmp_name)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.cfp_session["files"][self.identifier]``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cfp_session["files"][self.identifier]` | P1: không có khóa `identifier` hoặc `{}` → trả về `None`; P2: có ≥1 mục hợp lệ `{field: {"tmp_name": ..., ...}}` | P3: mục thiếu khóa `"tmp_name"` → `KeyError` | số mục `len(saved_files)` = 0 (biên dưới), 1 (cận biên), 2 (cận biên) |
| `self.file_storage.open(tmp_name)` | P1: mở thành công mọi file → trả về `dict[str, UploadedFile]`; P2: một phần file ném `FileNotFoundError` → trả về các file còn lại & dọn session; P3: mọi file ném `FileNotFoundError` → trả về `None` & dọn session thành `{}` | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-139-BB-01 | `saved_files`: P1 (chưa có khóa `identifier`) | `cfp_session={"files": {}}`, `identifier="info"` | `FormFlowStep.get_files(step)` | Trả về `None`; `cfp_session["files"]` vẫn là `{}` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-02 | `saved_files`: P2; `file_storage.open`: P1 (tất cả mở thành công) | `saved_files={"avatar": {"tmp_name": "tmp1", "name": "a.png", "content_type": "image/png", "size": 4}}`, `open("tmp1")` trả về `BytesIO(b"data")` | `FormFlowStep.get_files(step)` | Trả về `{"avatar": UploadedFile(name="a.png", size=4)}`; `"tmp_name"` vẫn còn trong `saved_files["avatar"]` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-03 | `saved_files`: P2; `file_storage.open`: P2 (1 thành công, 1 `FileNotFoundError`) | `saved_files` gồm `"ok"` (`tmp_ok`) và `"missing"` (`tmp_miss`); `open("tmp_miss")` ném `FileNotFoundError` | `FormFlowStep.get_files(step)` | Trả về dict chỉ chứa `"ok"`; `cfp_session["files"]["info"]` chỉ còn khóa `"ok"` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-04 | `saved_files`: P2; `file_storage.open`: P3 (tất cả `FileNotFoundError`) | `saved_files` có `"missing"` (`tmp_miss`); `open` ném `FileNotFoundError` | `FormFlowStep.get_files(step)` | Trả về `None`; `cfp_session["files"]["info"] == {}` | Đúng như kết quả mong đợi | Pass |
| V2-139-BB-05 | `saved_files`: P3 (thiếu khóa `"tmp_name"`) | `saved_files={"broken": {"name": "x.txt"}}` | `FormFlowStep.get_files(step)` | Ném `KeyError("tmp_name")` | Đúng như kết quả mong đợi | Pass |
