# U170 · `EventLive.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 229–253)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U170_EventLive_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST action | P1: 'activate'; P2: khác 'activate' (vd 'deactivate') | P3: thiếu/giá trị lạ -> rơi vào nhánh ẩn | không có biên số – chỉ phân hoạch |
| Input [self, request] → event.is_public | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| activate_event trả exceptions | P1: rỗng (kèm extra_messages 0..n); P2: >=1 exception | - | số extra_messages: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U170-BB-01 | POST action: P1; event.is_public: P2; activate_event trả exceptions: P1 | event chưa public; activate_event trả ([], ['m1']) | POST action=activate | activate_event được gọi; 2 messages.success: 'This event is now public.', 'm1'; redirect 302 event.orga_urls.base | Đúng như kết quả mong đợi | Pass |
| U170-BB-02 | activate_event trả exceptions: P2 | event chưa public; activate_event trả (['Missing **room**'], []) | POST action=activate | messages.error chứa HTML render markdown '<strong>room</strong>'; không có messages.success; event vẫn không public; redirect orga base | Đúng như kết quả mong đợi | Pass |
| U170-BB-03 | POST action: P2; event.is_public: P1 | event public | POST action=deactivate | deactivate_event(event, user) được gọi; messages.success 'This event is now hidden.'; redirect | Đúng như kết quả mong đợi | Pass |
| U170-BB-04 | POST action: P3 | event public | POST không có action | Mong đợi không thay đổi/400; thực tế event bị ẩn ('This event is now hidden.') [NGHI LỖI: mọi action khác 'activate' kể cả thiếu đều ẩn sự kiện] | XFAIL (NGHI LỖI: thiếu action vẫn ẩn sự kiện) | XFAIL |
