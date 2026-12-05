# Bộ kiểm thử Hộp đen hợp nhất — V2-030 (`ActionsColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_030_ActionsColumn_render.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.actions`, `record.pk`, `quyền`, `condition`, `destructive`, `as_button / in_menu`, `table.context`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.actions` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác rỗng; P2: rỗng | - | không có biên số – chỉ phân hoạch |
| `record.pk` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có | P2: None/không có | không có biên số – chỉ phân hoạch |
| `quyền` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: table.has_update_permission=True; P2: =False; P3: table không có thuộc tính -> user.has_perm | - | không có biên số – chỉ phân hoạch |
| `condition` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: callable trả True; P3: trả False | - | không có biên số – chỉ phân hoạch |
| `destructive` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| `as_button / in_menu` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mặc định True; P2: as_button=False; P3: in_menu=False | - | không có biên số – chỉ phân hoạch |
| `table.context` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: dict có request; P2: không có thuộc tính context | P3: context=None | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U047-BB-01` | Phân hoạch | self.actions: P1; record.pk: P1; quyền: P1; condition: P1; destructive: P1; as_button / in_menu: P1; table.context: P1 | actions={'edit':{}}, table.has_update_permission=True, record.urls.edit='/e/1' | column.render(record, table) | html bắt đầu '<div class="action-column">' chứa <a href="/e/1" ...fa-edit...> và dropdown menu có mục 'Edit' | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-02` | Phân hoạch | self.actions: P2 | ActionsColumn(actions={}) | record pk=1 | '' | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-03` | Phân hoạch | quyền: P2 | table.has_update_permission=False | actions={'edit':{}} | '<div class="action-column"></div>' (không nút, không menu) | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-04` | Phân hoạch | quyền: P3; condition: P2; table.context: P2 | table không có thuộc tính has_update_permission và không có context; table.user.has_perm('update', record)=True; record.pk=1, record.urls.edit='/e/1' | actions={'edit':{'permission':'update','condition': lambda r: True,'title':'Edit','icon':'edit','url':'urls.edit'}} | action được hiển thị: html '<div class="action-column">' chứa nút <a href="/e/1" ...fa-edit...> và mục menu 'Edit' (request=None, user lấy từ table.user) | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-05` | Phân hoạch | condition: P3 | action {'condition': lambda r: False} | column.render(record, table) | action bị ẩn | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-06` | Phân hoạch | destructive: P2 | actions={'edit':{},'delete':{}}, đủ quyền, có request path '/orga/x?page=2' | column.render(record, table) | menu có mục Edit, '<hr>', rồi mục Delete danger với href '/d/1?next=/orga/x%3Fpage%3D2'; không có nút delete ngoài menu | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-07` | Phân hoạch | as_button / in_menu: P2 | action {'as_button':False,'title':'Send'} | column.render(record, table) | không có nút, chỉ mục menu | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-08` | Phân hoạch | as_button / in_menu: P3 | action {'in_menu':False} | column.render(record, table) | chỉ có nút, không có dropdown menu | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-09` | Phân hoạch | record.pk: P2 | actions={'edit':{}} | record chưa lưu (pk=None) | '' | Đúng như kết quả mong đợi | **Pass** |
| `U047-BB-10` | Phân hoạch | table.context: P3 | table.context=None | actions hợp lệ | kỳ vọng xử lý như không có request; thực tế AttributeError ('NoneType'.get) [NGHI LỖI] | XFAIL (NGHI LỖI: table.context=None gây AttributeError) | **XFAIL** |
