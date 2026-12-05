# Hướng dẫn Phân tích & Chọn Ngữ cảnh trước khi Đưa vào Prompt

Vì dự án **pretalx** có hơn 3.500 hàm/phương thức, không thể đưa toàn bộ mã nguồn vào một prompt. Trước khi chạy **Prompt 1 (Đặc tả)**, **Prompt 2 (Hộp đen)** hoặc **Prompt 3 (Hộp trắng)** cho một unit, cần thực hiện bước lọc ngữ cảnh dưới đây để mô hình chỉ nhận đúng thông tin cần thiết, tránh đoán mò tên trường hoặc bịa hàm không có thật.

---

## 1. Quy tắc chung khi chọn ngữ cảnh

1. **Tuyệt đối loại trừ `src/tests/`** khỏi ngữ cảnh đọc mã (ngoại trừ danh sách hàm tạo dữ liệu mẫu trong `src/tests/factories/` và `src/tests/utils.py` khi viết code pytest ở Bước 2 và Bước 3).
2. **Chỉ lấy phần liên quan trực tiếp đến unit**, không copy cả file dài hàng nghìn dòng nếu unit chỉ dài 30 dòng.
3. **Luôn giữ nguyên số dòng gốc** khi trích mã nguồn cho Đặc tả và Hộp trắng, để khớp với CFG và báo cáo `coverage.py`.

---

## 2. Danh sách kiểm tra ngữ cảnh theo từng Prompt

### A. Ngữ cảnh cho Prompt 1 (Sinh Đặc tả)
Cần lấy đúng 4 phần sau:
1. **Thông tin định danh của unit**: mã `Uxxx`, tên đầy đủ (`Class.method` hoặc `function`), loại (`hàm`, `phương thức`, `thuộc tính`, `constructor`), tệp nguồn, dòng bắt đầu–kết thúc, độ phức tạp `CC`.
2. **Toàn bộ thân mã nguồn của unit** (gồm decorator như `@cached_property`, `@property`, `@classmethod`, chữ ký hàm và docstring nếu có).
3. **Định nghĩa các hằng số, kiểu liệt kê (`Enum`) và trường model mà unit đọc trực tiếp**:
   - Ví dụ với `Submission.editable` (`U038`): cần trích thêm `SubmissionStates` (các trạng thái `DRAFT`, `SUBMITTED`, `accepted_states`) và các trường liên quan trên `Submission`, `SubmissionType`, `Track`, `SubmitterAccessCode`, `CfP`.
4. **Chữ ký / hành vi ngắn của các hàm nội bộ mà unit gọi sang** (chỉ trích 1–2 cấp nếu hành vi không tự giải thích qua tên, ví dụ `time_valid` trên `SubmitterAccessCode` hay `get_feature_flag`).

### B. Ngữ cảnh cho Prompt 2 (Thiết kế & Code Hộp đen)
**Không đưa CFG hay nội dung cài đặt chi tiết bên trong các nhánh `if` để tránh làm lệch tư duy hộp đen.** Chỉ đưa:
1. **Đặc tả Input / Output của unit** (kết quả từ Prompt 1 trong `reports/dac_ta_400_unit.md`).
2. **Chữ ký hàm / cách khởi tạo đối tượng** (tên tham số, giá trị mặc định, kiểu trả về) để viết đúng lời gọi Python.
3. **Ràng buộc dữ liệu thật của hệ thống / Django** (ví dụ: trường nào `NOT NULL`, giá trị hợp lệ của `ChoiceField` hoặc `Enum`, kiểu chuỗi đa ngôn ngữ `i18n`).
4. **Danh sách công cụ dựng dữ liệu sẵn có** trong dự án:
   - Các factory thường dùng từ `tests.factories` (`EventFactory`, `SubmissionFactory`, `SubmissionTypeFactory`, `TrackFactory`, `SubmitterAccessCodeFactory`, `SpeakerFactory`, `QuestionFactory`, `ReviewFactory`, `RoomFactory`, `ScheduleFactory`, `TalkSlotFactory`, `UserFactory`, ...).
   - Các helper từ `tests.utils` (`make_request`, `make_view`, `make_orga_user`, ...).
   - Thư viện giả lập thời gian `freezegun.freeze_time`.

### C. Ngữ cảnh cho Prompt 3 (Thiết kế & Code Hộp trắng C2)
Cần đưa đủ 4 phần sau:
1. **Mã nguồn đầy đủ của unit có đánh số dòng** (trùng với dòng mà `coverage.py` đo).
2. **CFG dựng sẵn từ công cụ tĩnh** (`tools/whitebox/wb_cfg.py`):
   - Số khối `N`, số cạnh `E`, độ phức tạp `V(G)`.
   - Sơ đồ các khối `START`, `B1, B2...`, `EXIT` và danh sách nhánh C2 (`Lxxx→Lyyy (Đúng/Sai/lặp/thoát)`).
   - Nếu là unit `C2 = N/A` (0 nhánh C2): đính kèm **danh sách điều kiện con** từ `tools/whitebox/wb_conditions.py` (toán tử `and`/`or`, biểu thức 3 ngôi `x if c else y`, vòng lặp/lọc trong list/dict comprehension).
3. **Cách cô lập unit khi viết test nhanh**:
   - Cho biết unit có thể chạy bằng đối tượng nhẹ (`types.SimpleNamespace`, `unittest.mock.MagicMock`, `monkeypatch`) hay bắt buộc cần bản ghi DB (`@pytest.mark.django_db` + `tests.factories`).
4. **Quy ước file đích & `conftest.py`**:
   - File test đặt tại `kiemthu_tests/Unit/whitebox/test_<ten_module>_units.py`, nhớ chú ý `kiemthu_tests/conftest.py` đã tự bật `scopes_disabled()`, reset cache và stub JS widget.

---

## 3. Prompt phụ (tùy chọn) dùng để lọc ngữ cảnh tự động

Nếu cần nhờ mô hình đọc một file nguồn dài trước rồi rút ra gói ngữ cảnh gọn cho các prompt sau, dùng mẫu ngắn dưới đây:

```markdown
Bạn đang chuẩn bị ngữ cảnh kiểm thử cho unit `<Tên_Unit>` tại `<Đường_dẫn_file>` (dòng `<a–b>`).
Hãy đọc phần mã nguồn đính kèm và trích ra đúng 4 mục sau (không viết test, không giải thích dài):
1. Toàn bộ code của unit (giữ nguyên số dòng).
2. Các hằng số, Enum, trường dữ liệu, hoặc hàm phụ mà unit đọc/gọi trực tiếp (chỉ trích những gì xuất hiện trong thân unit).
3. Cách gọi unit (là hàm độc lập, method cần instance, property, hay form/view Django) và các phụ thuộc bắt buộc (DB, request, thời gian hiện tại, ngôn ngữ, cờ tính năng).
4. Các ràng buộc kiểu/giá trị đặc biệt (ví dụ trường không được rỗng/None, kiểu ngày giờ có múi giờ, chuỗi đa ngôn ngữ).
```
