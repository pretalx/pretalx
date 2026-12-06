# Kiểm thử Hộp đen hợp nhất — V2-139 (`FormFlowStep.get_files`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_139_FormFlowStep_get_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách tệp đã lưu theo bước (self.cfp_session["files"][self.identifier]) | Số lượng phần tử (bước nhảy 1) | 3 tệp | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Khóa định danh bước (self.identifier), Hàm mở tệp tạm (self.file_storage.open).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách tệp đã lưu theo bước (self.cfp_session["files"][self.identifier]) | P1: không có khóa bước hoặc rỗng {} → trả về None; P2: có ≥1 mục hợp lệ {field: {"tmp_name": ..., ...}} | P3: mục thiếu khóa "tmp_name" → KeyError |
| Khóa định danh bước (self.identifier) | P1: có mặt trong cfp_session["files"]; P2: chưa có mặt trong cfp_session["files"] | Không áp dụng |
| Hàm mở tệp tạm (self.file_storage.open) | P1: mở thành công mọi file → trả về dict[str, UploadedFile]; P2: một phần file ném FileNotFoundError → trả về các file còn lại & dọn session; P3: mọi file ném FileNotFoundError → trả về None & dọn session thành {} | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-139-BB-01` | Phân hoạch | saved_files: P1 (chưa có khóa identifier) | cfp_session={"files": {}}, identifier="info" | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"] vẫn là {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-02` | Phân hoạch | saved_files: P2; file_storage.open: P1 (tất cả mở thành công) | saved_files={"avatar": {"tmp_name": "tmp1", "name": "a.png", "content_type": "image/png", "size": 4}}, open("tmp1") trả về BytesIO(b"data") | FormFlowStep.get_files(step) | Trả về {"avatar": UploadedFile(name="a.png", size=4)}; "tmp_name" vẫn còn trong saved_files["avatar"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-03` | Phân hoạch | saved_files: P2; file_storage.open: P2 (1 thành công, 1 FileNotFoundError) | saved_files gồm "ok" (tmp_ok) và "missing" (tmp_miss); open("tmp_miss") ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về dict chỉ chứa "ok"; cfp_session["files"]["info"] chỉ còn khóa "ok" | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-04` | Phân hoạch | saved_files: P2; file_storage.open: P3 (tất cả FileNotFoundError) | saved_files có "missing" (tmp_miss); open ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"]["info"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-05` | Phân hoạch | saved_files: P3 (thiếu khóa "tmp_name") | saved_files={"broken": {"name": "x.txt"}} | FormFlowStep.get_files(step) | Ném KeyError("tmp_name") | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-06` | Biên | len(saved_files) = 0 (min, vòng lặp 0 lần) | cfp_session={"files": {"info": {}}} | FormFlowStep.get_files(step) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-07` | Cận biên | len(saved_files) = 1 (min+1, vòng lặp 1 lần, hợp lệ) | saved_files có 1 mục "f1" mở thành công | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa khóa "f1" (UploadedFile) | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-08` | Cận biên | len(saved_files) = 2 (min+2, vòng lặp 2 lần, 1 hợp lệ + 1 mất) | saved_files có 2 mục "f1" (tồn tại) và "f2" (FileNotFoundError) | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa "f1"; cfp_session["files"]["info"] còn 1 khóa "f1" | Đúng như kết quả mong đợi | **Pass** |
