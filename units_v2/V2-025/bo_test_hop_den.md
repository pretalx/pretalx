# Kiểm thử Hộp đen hợp nhất — V2-025 (`TableExportViewData.get`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_025_TableExportViewData_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Filterset & table_filter | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | số filter trong filterset.filters: 0, 1 |
| Table_export.ordering | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số phần tử `len(ordering)`: `0`, `1` |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền xuất (can_export), List_url (table_class.get_list_url), Query sau tổng hợp.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền xuất (can_export) | P1: True | P2: False → Http404 |
| List_url (table_class.get_list_url) | P1: chuỗi URL hợp lệ (vd. '/orga/list/') | P2: None / '' → Http404 |
| Filterset & table_filter | P1: filterset là None; P2: filterset có filter có initial != None và chưa có trong query (gán EMPTY_VALUE); P3: filterset có filter không thỏa điều kiện | — |
| Table_export.ordering | P1: rỗng / None; P2: không rỗng (vd. ['title']) | — |
| Query sau tổng hợp | P1: rỗng → redirect list_url; P2: có tham số → redirect list_url?query | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-025-BB-01` | Phân hoạch | can_export: P2 | can_export trả về False | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-02` | Phân hoạch | can_export: P1; list_url: P2 | get_list_url trả về '' | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-03` | Phân hoạch | can_export: P1; list_url: P1; filterset: P1; ordering: P1; query: P1 | filters={}, filterset=None, ordering=[] | get(request) | Redirect tới '/orga/list/' (không có '?') | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-04` | Phân hoạch | filterset: P2; ordering: P1; query: P2 | filters={}, filterset có filter param='state', get_initial()='accepted' | get(request) | Redirect tới '/orga/list/?state=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-05` | Phân hoạch | filterset: P3; ordering: P2; query: P2 | filters={'state': 'submitted'}, ordering=['title', '-code'], prefix='p-', order_by_field='sort' | get(request) | Redirect tới '/orga/list/?...' chứa state=submitted và p-sort=title&p-sort=-code | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-06` | Biên | len(filterset.filters) = 0 (min) | filters={}, filterset.filters={}, ordering=[] | get(request) | Redirect '/orga/list/' (không có query) | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-07` | Cận biên | len(filterset.filters) = 1 (min+1) | filters={}, 1 filter có initial='x', ordering=[] | get(request) | Redirect '/orga/list/?f=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-08` | Biên | len(table_export.ordering) = 0 (min) | filters={}, filterset=None, ordering=[] | get(request) | Redirect '/orga/list/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-09` | Cận biên | len(table_export.ordering) = 1 (min+1) | filters={}, filterset=None, ordering=['title'] | get(request) | Redirect '/orga/list/?sort=title' | Đúng như kết quả mong đợi | **Pass** |
