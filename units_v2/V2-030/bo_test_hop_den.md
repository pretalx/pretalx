# Kiểm thử Hộp đen hợp nhất — V2-030 (`ActionsColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_030_ActionsColumn_render.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.actions | P1: khác rỗng; P2: rỗng | — |
| Record.pk | P1: có | P2: None/không có |
| Quyền | P1: table.has_update_permission=True; P2: =False; P3: table không có thuộc tính -> user.has_perm | — |
| Condition | P1: None; P2: callable trả True; P3: trả False | — |
| Destructive | P1: False; P2: True | — |
| As_button / in_menu | P1: mặc định True; P2: as_button=False; P3: in_menu=False | — |
| Table.context | P1: dict có request; P2: không có thuộc tính context | P3: context=None |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-030-BB-01` | Phân hoạch | self.actions: P1; record.pk: P1; quyền: P1; condition: P1; destructive: P1; as_button / in_menu: P1; table.context: P1 | actions={'edit':{}}, table.has_update_permission=True, record.urls.edit='/e/1' | column.render(record, table) | html bắt đầu '<div class="action-column">' chứa <a href="/e/1" ...fa-edit...> và dropdown menu có mục 'Edit' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-02` | Phân hoạch | self.actions: P2 | ActionsColumn(actions={}) | record pk=1 | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-03` | Phân hoạch | quyền: P2 | table.has_update_permission=False | actions={'edit':{}} | '<div class="action-column"></div>' (không nút, không menu) | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-04` | Phân hoạch | quyền: P3; condition: P2; table.context: P2 | table không có thuộc tính has_update_permission và không có context; table.user.has_perm('update', record)=True; record.pk=1, record.urls.edit='/e/1' | actions={'edit':{'permission':'update','condition': lambda r: True,'title':'Edit','icon':'edit','url':'urls.edit'}} | action được hiển thị: html '<div class="action-column">' chứa nút <a href="/e/1" ...fa-edit...> và mục menu 'Edit' (request=None, user lấy từ table.user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-05` | Phân hoạch | condition: P3 | action {'condition': lambda r: False} | column.render(record, table) | action bị ẩn | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-06` | Phân hoạch | destructive: P2 | actions={'edit':{},'delete':{}}, đủ quyền, có request path '/orga/x?page=2' | column.render(record, table) | menu có mục Edit, '<hr>', rồi mục Delete danger với href '/d/1?next=/orga/x%3Fpage%3D2'; không có nút delete ngoài menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-07` | Phân hoạch | as_button / in_menu: P2 | action {'as_button':False,'title':'Send'} | column.render(record, table) | không có nút, chỉ mục menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-08` | Phân hoạch | as_button / in_menu: P3 | action {'in_menu':False} | column.render(record, table) | chỉ có nút, không có dropdown menu | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-09` | Phân hoạch | record.pk: P2 | actions={'edit':{}} | record chưa lưu (pk=None) | '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-030-BB-10` | Phân hoạch | table.context: P3 | table.context=None | actions hợp lệ | kỳ vọng xử lý như không có request; thực tế AttributeError ('NoneType'.get) [NGHI LỖI] | Fail (NGHI LỖI: table.context=None gây AttributeError) | **Fail** |
