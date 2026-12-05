# U047 · `ActionsColumn.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 376–418)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U047_ActionsColumn_render.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.actions`, `record.pk`, `quyền`, `condition`, `destructive`, `as_button / in_menu`, `table.context`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.actions | P1: khác rỗng; P2: rỗng | - | không có biên số – chỉ phân hoạch |
| record.pk | P1: có | P2: None/không có | không có biên số – chỉ phân hoạch |
| quyền | P1: table.has_update_permission=True; P2: =False; P3: table không có thuộc tính -> user.has_perm | - | không có biên số – chỉ phân hoạch |
| condition | P1: None; P2: callable trả True; P3: trả False | - | không có biên số – chỉ phân hoạch |
| destructive | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| as_button / in_menu | P1: mặc định True; P2: as_button=False; P3: in_menu=False | - | không có biên số – chỉ phân hoạch |
| table.context | P1: dict có request; P2: không có thuộc tính context | P3: context=None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U047-BB-01 | self.actions: P1; record.pk: P1; quyền: P1; condition: P1; destructive: P1; as_button / in_menu: P1; table.context: P1 | actions={'edit':{}}, table.has_update_permission=True, record.urls.edit='/e/1' | column.render(record, table) | html bắt đầu '<div class="action-column">' chứa <a href="/e/1" ...fa-edit...> và dropdown menu có mục 'Edit' | Đúng như kết quả mong đợi | Pass |
| U047-BB-02 | self.actions: P2 | ActionsColumn(actions={}) | record pk=1 | '' | Đúng như kết quả mong đợi | Pass |
| U047-BB-03 | quyền: P2 | table.has_update_permission=False | actions={'edit':{}} | '<div class="action-column"></div>' (không nút, không menu) | Đúng như kết quả mong đợi | Pass |
| U047-BB-04 | quyền: P3; condition: P2; table.context: P2 | table không có thuộc tính has_update_permission và không có context; table.user.has_perm('update', record)=True; record.pk=1, record.urls.edit='/e/1' | actions={'edit':{'permission':'update','condition': lambda r: True,'title':'Edit','icon':'edit','url':'urls.edit'}} | action được hiển thị: html '<div class="action-column">' chứa nút <a href="/e/1" ...fa-edit...> và mục menu 'Edit' (request=None, user lấy từ table.user) | Đúng như kết quả mong đợi | Pass |
| U047-BB-05 | condition: P3 | action {'condition': lambda r: False} | column.render(record, table) | action bị ẩn | Đúng như kết quả mong đợi | Pass |
| U047-BB-06 | destructive: P2 | actions={'edit':{},'delete':{}}, đủ quyền, có request path '/orga/x?page=2' | column.render(record, table) | menu có mục Edit, '<hr>', rồi mục Delete danger với href '/d/1?next=/orga/x%3Fpage%3D2'; không có nút delete ngoài menu | Đúng như kết quả mong đợi | Pass |
| U047-BB-07 | as_button / in_menu: P2 | action {'as_button':False,'title':'Send'} | column.render(record, table) | không có nút, chỉ mục menu | Đúng như kết quả mong đợi | Pass |
| U047-BB-08 | as_button / in_menu: P3 | action {'in_menu':False} | column.render(record, table) | chỉ có nút, không có dropdown menu | Đúng như kết quả mong đợi | Pass |
| U047-BB-09 | record.pk: P2 | actions={'edit':{}} | record chưa lưu (pk=None) | '' | Đúng như kết quả mong đợi | Pass |
| U047-BB-10 | table.context: P3 | table.context=None | actions hợp lệ | kỳ vọng xử lý như không có request; thực tế AttributeError ('NoneType'.get) [NGHI LỖI] | XFAIL (NGHI LỖI: table.context=None gây AttributeError) | XFAIL |
