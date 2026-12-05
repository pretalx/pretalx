# U278 · `ActionConfirmMixin.action_back_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 435–441)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U278_ActionConfirmMixin_action_back_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET next | P1: URL nội bộ | P2: vắng/URL ngoài host (bị loại) | không có biên số – chỉ phân hoạch |
| GET back | P1: có giá trị | P2: vắng | không có biên số – chỉ phân hoạch |
| request.path | P1: đường dẫn nhiều cấp có '/' cuối; P2: '/' gốc | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U278-BB-01 | GET next: P1; GET back: P1; request.path: P1 | - | GET /orga/x/5/delete/?next=/orga/x/&back=/orga/y/ | Trả '/orga/x/?back=%2Forga%2Fy%2F' (next ưu tiên hơn back; get_next_url nối các tham số GET còn lại vào sau) | Đúng như kết quả mong đợi | Pass |
| U278-BB-02 | GET next: P2; GET back: P1; request.path: P1 | - | GET /orga/x/5/delete/?next=https://evil.com/&back=https://evil.com/x | next ngoài host bị loại; trả giá trị back 'https://evil.com/x' [NGHI LỖI: tham số back không được kiểm tra host như next -> open redirect qua nút Back] | Đúng như kết quả mong đợi | Pass |
| U278-BB-03 | GET next: P1; GET back: P2; request.path: P1 | - | GET /orga/x/5/delete/?next=/orga/x/ (không back) | Trả '/orga/x/' | Đúng như kết quả mong đợi | Pass |
| U278-BB-04 | GET next: P2; GET back: P2; request.path: P1 | - | GET /orga/event/democon/talks/5/delete/ (không next, không back) | Trả '/orga/event/democon/talks/5' (rsplit lên một cấp) | Đúng như kết quả mong đợi | Pass |
| U278-BB-05 | GET next: P2; GET back: P2; request.path: P2 | - | GET / (không next, không back) | Trả '' (get_back_button sẽ dùng '..') | Đúng như kết quả mong đợi | Pass |
