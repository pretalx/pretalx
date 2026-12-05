# U015 · `nav_typeahead` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/typeahead.py` (dòng 84–224)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U015_nav_typeahead.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET['query'] (sau json.dumps escape) | Q0: rỗng/thiếu → chỉ events; Q1: len 1–2 (không tìm submission/speaker); Q2: len ≥3 | Q3: ký tự non-ASCII/ngoặc kép (bị escape) | len: 0, 2 (min-1), 3 (min), 4 (min+1) |
| GET['page'] | G1: số nguyên ≥1; G2: không phải số → 1 | G3: ≤0 (offset âm) | 0, 1, 2 |
| GET['organiser'] | O1: thiếu; O2: pk organiser user thuộc | O3: không phải số | không có biên số – chỉ phân hoạch |
| Input [request] → show_user (query khớp email/name của user) | U1: True; U0: False | - | không có biên số – chỉ phân hoạch |
| request.user.is_administrator | A1: True (tìm User); A0: False | - | không có biên số – chỉ phân hoạch |
| quyền change submission ở event | S1: có event; S0: không (reviewer-only) | - | không có biên số – chỉ phân hoạch |
| số event khi query rỗng | ≥0 | - | 4, 5, 6 (ngưỡng has_more = >5) |
| Input [request] → total so với offset+pagesize (20) | more=True khi total ≥ offset+20 | - | 19, 20, 21 |
| exact match (slug/name/code bằng query) | X1: có → đưa lên đầu; X0: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U015-BB-01 | query: Q0 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/; U có 3 event | không có query | 200 JSON results gồm 3 event (sắp -date_from), mỗi item không có khoá 'exact'; has_more_events=False; pagination.more=False | Đúng như kết quả mong đợi | Pass |
| U015-BB-02 | query: Q1 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og'); GET /orga/nav/typeahead/; submission 'abc talk' trong event U có quyền sửa | query='a' | Không có item type 'submission' hoặc 'speaker' trong results (len < 3) | Đúng như kết quả mong đợi | Pass |
| U015-BB-03 | query: Q2; page: G1; organiser: O1; show_user: U0; is_administrator: A0; quyền change submission: S1; exact: X0 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/; submission title 'abc talk' | query='abc', page=1 | results có item {'type':'submission','name':'Session abc talk',...} | Đúng như kết quả mong đợi | Pass |
| U015-BB-04 | query: Q2; show_user: U1; organiser: O2; page: G2 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/ | query='ulla', organiser=OG.pk, page='x' | page='x' → ValueError bị suppress, page=1; results[0] là item user {'type':'user','name':str(U),'url':'/orga/me'}; item organiser OG xuất hiện đúng 1 lần ở vị trí index 1 (sau user) | Đúng như kết quả mong đợi | Pass |
| U015-BB-05 | query: Q2; is_administrator: A1 | user admin (is_administrator=True); user khác email 'zed@x.com' | query='zed' | results có item {'type':'user.admin','name':'User ...','email':'zed@x.com'}; user thường thì không có | Đúng như kết quả mong đợi | Pass |
| U015-BB-06 | query: Q2; quyền change submission: S0 | user reviewer-only (không có quyền change submission); submission 'abc talk' | query='abc' | Không có item 'submission' (chỉ speaker nếu được phép xem) | Đúng như kết quả mong đợi | Pass |
| U015-BB-07 | query: Q2; exact: X1 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/; event slug 'conf24' và event 'conf24-extra' | query='conf24' | Item event 'conf24' đứng đầu results (exact); không item nào còn khoá 'exact' | Đúng như kết quả mong đợi | Pass |
| U015-BB-08 | query: Q3 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/; event tên 'Café Conf' | query='Café' | Mong đợi tìm thấy 'Café Conf'. Thực tế json.dumps escape thành 'Caf\\u00e9' → không khớp [NGHI LỖI: query non-ASCII/có dấu ngoặc kép bị escape trước khi tìm] | XFAIL (NGHI LỖI: query non-ASCII bị json.dumps escape trước khi tìm) | XFAIL |
| U015-BB-09 | organiser: O3 | user U (email u@x.com, name 'Ulla') thuộc team organiser OG (slug 'og') có các event; GET /orga/nav/typeahead/ | query='ulla', organiser='abc' | Mong đợi bỏ qua organiser không hợp lệ. Thực tế Q(pk='abc') → ValueError → 500 [NGHI LỖI: organiser không được ép kiểu/validate] | XFAIL (NGHI LỖI: organiser không được ép kiểu/validate -> ValueError) | XFAIL |
