# Thống kê Unit có thể kiểm thử

## Công cụ và định nghĩa đếm

Báo cáo được sinh bởi **Radon 6.0.1**, công cụ phân tích tĩnh Python. Radon đọc AST và xuất các block hàm, phương thức, lớp cùng vị trí dòng và độ phức tạp. Danh sách đầy đủ ở `unit_inventory.csv`; số tổng hợp và phiên bản công cụ ở `unit_inventory.json`.

Theo quy ước kiểm thử của pretalx, mỗi hàm, phương thức/property và lớp là một mục tiêu kiểm thử. Vì vậy báo cáo tổng hợp các block mà Radon phát hiện: function + method + class. Property đã được tính như một method, không đếm đôi. Radon chỉ phát sinh class block cho lớp có nội dung mà nó phân tích được; lớp chỉ chứa dữ liệu có thể không xuất hiện như một block độc lập. Hãy đưa định nghĩa này vào báo cáo môn học để mẫu số được rõ ràng.

Mã nguồn kiểm tra: `src/pretalx`. Bỏ qua tests, migrations, mã local, settings, entrypoint/URL/WSGI và các lệnh quản trị được cấu hình loại khỏi phạm vi kiểm thử. Đây là một **danh sách mục tiêu tĩnh**; nó không chứng minh mỗi mục tiêu đều có logic nghiệp vụ độc lập. Cần xem danh sách CSV và loại mục tiêu framework/generated nếu giảng viên quy định khác.

## Chạy lại và xuất báo cáo

Trong PowerShell tại thư mục gốc repository:

```powershell
.\.venv\Scripts\python.exe -m pip install radon==6.0.1
.\.venv\Scripts\python.exe tools\count_testable_units.py
```

Lệnh tạo/cập nhật:

- `reports/unit_inventory.csv`: từng block, đường dẫn, tên, dòng bắt đầu/kết thúc, CC/rank và cột chọn mẫu 10%.
- `reports/unit_inventory.json`: phiên bản Radon, quy tắc/phạm vi đếm, tổng theo loại, số mẫu, seed và lỗi parse nếu có.
- `reports/unit_sample_assignment.csv`: chỉ 432 mục tiêu trong mẫu, đã sắp theo CC giảm dần, có cột trống để phân công và theo dõi việc viết test.
- `reports/unit_branch_sample_400.csv`: 400 hàm/phương thức có CC > 1, lấy mẫu phân tầng theo độ phức tạp, có cột trống để phân công.
- `reports/unit_branch_sample_400.json`: nguồn, seed, số ứng viên và số được chọn trong từng tầng CC.

Mẫu 10% được chọn ngẫu nhiên có seed cố định `20261202`, làm tròn lên (`ceil`) và tái lập được. Có thể đổi seed hoặc phần trăm:

```powershell
.\.venv\Scripts\python.exe tools\count_testable_units.py --sample-percent 10 --seed 20261202
```

Nếu đổi seed, danh sách mục tiêu trong mẫu đổi theo. Lưu CSV cùng báo cáo kiểm thử để ghi rõ những unit nhóm đã chọn.

## Chia danh sách cho thành viên

Mở `unit_sample_assignment.csv` trong Excel hoặc LibreOffice. File đã chỉ chứa mẫu 10% và sắp unit CC cao trước để tiện cân tải. Điền cột `member`; mỗi người nhận xấp xỉ `ceil(432 / số_thành_viên)` unit, chia phần dư cho những người đầu danh sách. Ví dụ 5 người nhận 87, 87, 86, 86, 86 unit.

Nếu muốn chia tự động trong Excel:

1. Gõ tên thành viên vào `N2:N20` (thay vùng này bằng đúng danh sách nhóm).
2. Sort danh sách theo `cyclomatic_complexity` từ lớn đến nhỏ.
3. Tại ô `A2` nhập công thức dưới đây, rồi kéo xuống hết các dòng có unit:

   ```excel
   =INDEX($N$2:$N$20,MOD(ROW()-2,COUNTA($N$2:$N$20))+1)
   ```

   Thay `$N$20` bằng dòng cuối có tên. Cách này luân phiên người nhận sau khi unit được sắp từ phức tạp đến đơn giản, giúp phân tán các unit nhiều nhánh hơn.

Trước khi chốt, rà theo `source_file`: các method cùng một module có thể dùng chung fixture hoặc cùng tệp test. Nếu muốn giảm xung đột khi viết code đồng thời, ưu tiên giao các dòng cùng `source_file` cho cùng người; sau đó cân lại số lượng/CC giữa mọi người. Tên tệp test nên theo layout hiện có của dự án, ví dụ module `src/pretalx/submission/rules.py` được kiểm thử ở `src/tests/submission/test_rules.py`.

Mỗi thành viên cập nhật các cột `black_box_techniques`, `white_box_target_C1_or_C2`, `test_file`, và `status`. Nhóm có thể thống nhất trạng thái `Todo`, `In progress`, `Review`, `Done`.

## Mẫu riêng khoảng 400 unit có nhánh

Nếu yêu cầu là chọn unit có nhánh để áp dụng CFT, chạy:

```powershell
.\.venv\Scripts\python.exe tools\count_testable_units.py
.\.venv\Scripts\python.exe tools\select_branch_units.py --count 400 --seed 20261202
```

Selector chỉ lấy function/method có **CC > 1** (Radon phát hiện thêm ít nhất một đường đi quyết định so với block thẳng). Nó chia mẫu thành 200 unit CC 2–5, 100 unit CC 6–10 và 100 unit CC 11+. Ở lần chạy hiện tại có 2.077 ứng viên; toàn bộ 100 unit CC 11+ được lấy, hai tầng thấp hơn được lấy ngẫu nhiên có seed cố định. Kết quả có CC từ 2 đến 38. Các block lớp không được đưa vào mẫu này vì CC của lớp tổng hợp độ phức tạp của các method, có thể làm đếm trùng.

Mẫu 400 này được ưu tiên trải đều độ phức tạp, không phải mẫu ngẫu nhiên tỷ lệ theo toàn bộ codebase. Nó là 400/4.316 ≈ 9,3% tổng block Radon đã đếm trước đó; ghi đúng mẫu số và quy tắc này trong báo cáo môn học. Nếu cần đúng 10% theo tổng 4.316 block, dùng danh sách `unit_sample_assignment.csv` (432 mục tiêu) hoặc tăng cỡ branch sample lên 432.

## Cách làm test cho mẫu 10%

Với từng dòng có `selected_for_sample=True`, ghi lại module, unit, kỹ thuật và tên test.

### Hộp đen

1. **Phân hoạch tương đương:** chia miền đầu vào thành nhóm hợp lệ/không hợp lệ hoặc các nhóm được kỳ vọng có cùng kết quả; chọn đại diện mỗi nhóm.
2. **Giá trị biên/cận biên:** với giới hạn `min`/`max`, kiểm tra giá trị ngay dưới, tại và ngay trên giới hạn; bổ sung giá trị rỗng hoặc giới hạn nếu kiểu dữ liệu cho phép.
3. **Bảng quyết định:** liệt kê các điều kiện đầu vào và kết quả/hành động tương ứng; tạo test cho từng tổ hợp có ý nghĩa, gộp các tổ hợp tương đương khi được giải thích.

### Hộp trắng: CFT

- **C1 – statement/line coverage:** các câu lệnh thực thi của unit được chạy ít nhất một lần.
- **C2 – branch coverage:** mỗi nhánh của quyết định được đi qua; với điều kiện Boolean thường phải kiểm tra cả kết quả đúng và sai.

Chọn một mức C1 hoặc C2 theo yêu cầu môn học và ghi mức đó cho từng unit. Độ phức tạp CC do Radon xuất ra giúp nhận ra unit có nhiều quyết định, nhưng **không phải** số test cần viết và cũng không thay cho coverage đo lúc chạy.

Ví dụ đo coverage khi đã viết test (điều chỉnh đường dẫn test và module theo unit đang làm):

```powershell
uv run pytest src/tests/path/to/test_module.py --cov=pretalx.module --cov-branch --cov-report=term-missing
```

`--cov-branch` bật thu nhánh; cấu hình dự án cũng bật branch coverage. Đọc báo cáo để xác nhận line/branch của module được test đã chạy. Với C1, kiểm tra cột line coverage; với C2, kiểm tra branch coverage và các nhánh còn thiếu.

## Ghi trong báo cáo môn học

Nêu phiên bản Radon, phạm vi nguồn, quy tắc loại trừ, định nghĩa Unit, tổng số từ JSON và công thức `ceil(tổng số unit × 10%)`. Phân biệt số unit trong mẫu với số test case: một unit có thể cần nhiều test để bao phủ các lớp tương đương, biên, tổ hợp quyết định hoặc các nhánh CFT.
