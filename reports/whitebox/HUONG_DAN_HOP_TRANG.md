# Kiểm thử hộp trắng 400 unit: phương pháp, công cụ và kết quả

## 1. Tiêu chí phủ: C2 (phủ nhánh)

Mọi cung ra khỏi một dòng quyết định (`if`/`elif`/`while`/`for`/`match case`) phải được ít nhất một test đi qua. Cung được tính đúng theo cách coverage.py đo khi chạy với `--branch`.

Với các unit mà coverage.py không ghi nhận cung nào (C2 = N/A), độ phủ được chứng minh bằng **bảng điều kiện**: mỗi điều kiện con và test case làm nó nhận từng kết quả.

> **Giải thích 7 unit `C2 = N/A` còn 1 kết quả `chưa phủ` (`U275`, `U284`, `U294`, `U318`, `U321`, `U357`, `U368`)**: cả 7 trường hợp đều là kết quả `không khớp` của khối `except <LoạiLỗi>` (tức trường hợp phát sinh một ngoại lệ *khác loại* không mong muốn thoát ra khỏi hàm, thậm chí `U275` dùng `except Exception` chỉ không khớp với `BaseException` như `KeyboardInterrupt`/`SystemExit`). Trong kiểm thử đơn vị chuẩn, mọi nhánh nghiệp vụ thực thi (`try` thành công và `except` bắt đúng lỗi dự kiến) đều đã được phủ đầy đủ; toàn bộ 53/60 unit N/A còn lại đạt 100% điều kiện con.

## 2. Cách tổ chức

```
reports/whitebox/
├── README.md                        ← mục lục: kết quả tổng + bảng 400 unit (có link tới từng thư mục)
├── HUONG_DAN_HOP_TRANG.md           ← tài liệu này
├── TONG_HOP_HOP_TRANG_400.csv       ← mỗi unit một dòng: CC, N, E, V(G), C2, số TC
├── BANG_TEST_CASE_HOP_TRANG_400.csv ← toàn bộ test case Uxxx-WB-nn
├── DANH_SACH_NHANH_400.csv          ← toàn bộ nhánh C2 và TC phủ từng nhánh
└── units/
    └── U038_Submission.editable/
        ├── README.md                ← thông tin, mã nguồn, CFG, V(G), nhánh → TC, bảng TC
        ├── test_cases.csv           ← bảng TC của riêng unit
        └── chay_test.ps1            ← chạy lại TC của unit và in C2 của riêng unit
```

Muốn xem hoặc kiểm tra lại một unit, mở `units/<mã>_<tên>/` rồi chạy:

```powershell
.\chay_test.ps1
```

Ví dụ kết quả in ra cho U038:

```
6 passed
U038 Submission.editable  (src/pretalx/submission/models/submission.py:353-393)
  [x] L365 -> L371 (Đúng)
  [x] L365 -> L385 (Sai)
  ...
C2 = 10/10 nhánh (100.0%)
```

## 3. Công cụ

Chỉ dùng thư viện đã có trong `.venv`, không cài thêm gói nào.

| Việc | Công cụ |
|---|---|
| Chạy test | pytest 9, pytest-django, pytest-cov 7.1 |
| Đo nhánh theo từng test | coverage.py 7.18 (`--cov-branch --cov-context=test`) |
| Dựng CFG | bộ phân tích tĩnh của coverage.py (`PythonParser.arcs()`) + `ast` |
| Vẽ CFG | Mermaid (GitHub và VS Code hiển thị trực tiếp) |
| Bảng điều kiện cho unit N/A | `sys.monitoring` (Python 3.13) qua plugin `tools/whitebox/wb_probe.py` |

Các script trong `tools/whitebox/`:

| Script | Vai trò |
|---|---|
| `wb_units.py` | Tìm lại vị trí 400 unit theo tên đầy đủ, vì số dòng trong `reports/unit_branch_sample_400.csv` đã cũ (67 unit bị lệch). |
| `wb_cfg.py` | Dựng CFG cho từng unit: gộp các dòng chạy liền nhau thành khối, gán nhãn cung (Đúng/Sai/lặp/thoát), tính N, E, V(G). |
| `wb_conditions.py` | Liệt kê điều kiện con (dùng cho unit N/A). |
| `wb_probe.py` | Plugin pytest ghi lại điều kiện con nào được mỗi test phủ. |
| `wb_report.py` | Ghép dữ liệu, chọn test case, sinh `README.md`, các tệp CSV và 400 thư mục unit. |
| `wb_check_unit.py` | In C2 của một unit từ một tệp dữ liệu coverage (được `chay_test.ps1` gọi). |

### Đo lại toàn bộ

Chạy từ thư mục gốc `pretalx` (PowerShell):

```powershell
.venv\Scripts\python.exe tools\whitebox\wb_cfg.py
```

```powershell
cd kiemthu_tests; $env:COVERAGE_FILE="../.wb_cache/.coverage"; $env:PYTHONPATH="../tools/whitebox"; ..\.venv\Scripts\python.exe -m pytest Unit/bo_test_c2 -p wb_probe --wb-probe=../reports/whitebox/data/probe_wb.json --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-context=test --cov-report= -q; cd ..
```

```powershell
.venv\Scripts\python.exe tools\whitebox\wb_report.py
```

Lần chạy gần nhất: 1317 test item đều đạt, mất khoảng 1 phút. `.wb_cache/` và `reports/whitebox/data/` là dữ liệu trung gian, đã bị `.gitignore` bỏ qua.

### Cách chọn test case

Với mỗi unit, mục tiêu cần phủ là các nhánh C2; với unit N/A, mục tiêu là các kết quả điều kiện con. Script chọn tham lam:
- mỗi bước lấy test phủ thêm nhiều mục tiêu chưa phủ nhất;
- ưu tiên test mang tên hàm của unit.

Mỗi test được chọn thành một test case `Uxxx-WB-nn`:
- **Đầu vào**: tham số `parametrize` của test; nếu test không có tham số, lấy kịch bản từ tên test;
- **Kết quả mong đợi**: tham số `expected` (nếu có) cùng các câu `assert`/`pytest.raises` trong thân test.

### Đối chiếu với coverage.py

coverage.py lưu cung theo số dòng vật lý và có thêm các bước nhảy ngược về dòng `with`. Script dùng chính hàm `PythonParser.translate_arcs()` của coverage.py để quy đổi. Đã kiểm tra chéo: tập nhánh của cả 400 unit trùng khớp với tập nhánh mà coverage.py tự tính.

## 4. Kết quả

| Chỉ số | Giá trị |
|---|---|
| Unit | 400 |
| Nhánh C2 đã phủ | **2636/2636 (100%)**; 340 unit có nhánh, cả 340 phủ đủ |
| Unit C2 = N/A | 60, có bảng điều kiện trong thư mục của từng unit |
| Test case hộp trắng | 991 |

**Lý do 60 unit không có nhánh**
- 53 unit ra quyết định bên trong biểu thức (`return a and b`, `x if c else y`, comprehension);
- 5 unit có quyết định duy nhất là khớp `except`;
- 2 unit có dòng quyết định bị cấu hình coverage của dự án loại trừ (`# noqa`, `# pragma: no cover`).

**So với `c2_report_400.md` cũ** (2626 nhánh, 63 unit N/A): vị trí unit giờ lấy theo mã nguồn hiện tại thay cho số dòng cũ trong CSV, và nhánh được tính trên đúng phạm vi hàm, có áp dụng các quy tắc loại trừ trong `pyproject.toml`.

**Về V(G)**: V(G) = số quyết định + 1, bằng `E − N + 2` khi CFG liên thông. Riêng U046 `Command.handle` có khối `finally` tách rời, nên công thức đầy đủ là `E − N + 2P` với P = 2. V(G) trên CFG theo dòng có thể nhỏ hơn CC của Radon, vì Radon còn đếm `and`/`or` và comprehension (ví dụ U020 ở dưới).

## 5. Năm unit tiêu biểu

### 5.1 U177 `validate_slot_within_event`: ví dụ đầy đủ

`schedule/validators/slot.py:8-14`, CC 7. Thư mục: [`units/U177_validate_slot_within_event`](units/U177_validate_slot_within_event/README.md).

```python
def validate_slot_within_event(value, *, event):
    if not value or not event:                                  # L9
        return                                                  # L10
    if event.datetime_from and value < event.datetime_from:     # L11
        raise ValidationError(_("Scheduled times cannot be before the event starts."))
    if event.datetime_to and value > event.datetime_to:         # L13
        raise ValidationError(_("Scheduled times cannot be after the event ends."))
```

CFG có N = 8 (6 khối cùng Bắt đầu và Kết thúc), E = 10 và 3 quyết định, nên **V(G) = 3 + 1 = 4 = 10 − 8 + 2**.

```mermaid
flowchart TD
  START(["Bắt đầu"]) --> B1{"L9: if not value or not event"}
  B1 -- Đúng --> B2["L10: return"]
  B1 -- Sai --> B3{"L11: if event.datetime_from and value #lt; event.datetime_from"}
  B3 -- Đúng --> B4["L12: raise ValidationError (trước giờ bắt đầu)"]
  B3 -- Sai --> B5{"L13: if event.datetime_to and value #gt; event.datetime_to"}
  B5 -- Đúng --> B6["L14: raise ValidationError (sau giờ kết thúc)"]
  B5 -- Sai --> EXIT(["Kết thúc"])
  B2 --> EXIT
  B4 --> EXIT
  B6 --> EXIT
```

Có 4 đường độc lập, ứng với 4 test case:

| Đường | TC | Đầu vào | Mong đợi |
|---|---|---|---|
| L9 Đúng | U177-WB-02 | `value=None` | trả về, không lỗi |
| L9 Sai → L11 Đúng | U177-WB-04 | sự kiện 9h–18h, `value` = 8h | ném `ValidationError` |
| L9 Sai → L11 Sai → L13 Đúng | U177-WB-03 | sự kiện 9h–18h, `value` = 19h | ném `ValidationError` |
| L9 Sai → L11 Sai → L13 Sai | U177-WB-01 | sự kiện không có mốc giờ | không lỗi |

Kết quả: C2 đạt 6/6 nhánh.

### 5.2 U038 `Submission.editable`: chuỗi `if` lồng nhau

`submission/models/submission.py:353-393`, CC 17, V(G) = 6. C2 đạt 10/10 nhánh với 6 TC, chia làm hai nhóm:
- **Trạng thái nháp**: kiểm tra mã truy cập theo track/loại bài và hạn nộp. Các TC U038-WB-01, -03, -04 phủ các nhánh L365 Đúng, L376 và L378.
- **Các trạng thái khác**: kiểm tra cờ `speakers_can_edit_submissions`, trạng thái `SUBMITTED` và pha review. Các TC U038-WB-02, -05, -06 phủ các nhánh L365 Sai, L385 và L388.

### 5.3 U021 `ApiPermission._has_permission`: CFG lớn

`api/permissions.py:29-85`, CC 19. CFG có N = 19, E = 28, **V(G) = 11**; C2 đạt 20/20 nhánh với 8 TC. Các nhánh tương ứng với các tầng kiểm tra trong docstring:
- token được phép truy cập sự kiện;
- người duyệt có được xem tên diễn giả không;
- token phủ hết sự kiện của ban tổ chức;
- quyền theo endpoint;
- quyền theo đối tượng.

### 5.4 U224 `is_agenda_visible`: C2 = N/A, dùng bảng điều kiện

```python
def is_agenda_visible(user, event):
    event = event.event
    return bool(
        event
        and event.is_public
        and event.get_feature_flag("show_schedule")
        and event.current_schedule
    )
```

Toàn bộ hàm là một khối thẳng nên V(G) = 1 và coverage.py không ghi nhận nhánh nào. Các quyết định nằm trong biểu thức `and`, nên được kiểm bằng bảng điều kiện:

| Điều kiện | Đúng | Sai |
|---|---|---|
| `event` | U224-WB-01, -02, -03 | U224-WB-04 (đối tượng không có sự kiện) |
| `event.is_public` | U224-WB-01, -03 | U224-WB-02 |
| `event.get_feature_flag("show_schedule")` | U224-WB-03 | U224-WB-01 |

Toán hạng cuối (`event.current_schedule`) không tạo lệnh nhảy: giá trị của nó được trả về trực tiếp.

### 5.5 U020 `draw_grid_for_day`: CC 19 nhưng V(G) = 3

`agenda/views/ascii.py:185-234`. Trên CFG chỉ có `if not talk_list` và một vòng `for`, nên V(G) = 3 và có 4 nhánh, phủ bằng 2 TC:
- U020-WB-02: ngày không có bài nói, mong đợi `None`;
- U020-WB-01: ngày có lịch, mong đợi lưới có tên phòng, giờ và tiêu đề.

Phần còn lại của CC 19 nằm trong các comprehension có `if`; coverage.py không coi đó là nhánh C2.
