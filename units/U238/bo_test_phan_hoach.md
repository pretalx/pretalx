# U238 · `CRUDView.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 455–460)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U238_CRUDView_get_success_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| next_url (?next=) | P1: URL nội bộ hợp lệ; P2: vắng | P3: URL ngoài host (bị loại -> None) | không có biên số – chỉ phân hoạch |
| self.action | P1: 'delete'; P2: 'create'/'update' | - | không có biên số – chỉ phân hoạch |
| detail_is_update | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U238-BB-01 | next_url (?next=): P1; self.action: P2; detail_is_update: P2 | CRUDView url_name='speaker', namespace='orga'; action='update', detail_is_update=False | GET ?next=/orga/event/democon/ | Trả '/orga/event/democon/' | Đúng như kết quả mong đợi | Pass |
| U238-BB-02 | next_url (?next=): P2; self.action: P1; detail_is_update: P1 | url_name='speaker', namespace='orga'; action='delete', detail_is_update=True | không next | Trả reverse('orga:speaker.list') | Đúng như kết quả mong đợi | Pass |
| U238-BB-03 | next_url (?next=): P2; self.action: P2; detail_is_update: P2 | url_name='speaker', namespace='orga'; action='update', detail_is_update=False, object pk=5 | không next | Trả reverse('orga:speaker.detail', kwargs={'pk':5}) | Đúng như kết quả mong đợi | Pass |
| U238-BB-04 | next_url (?next=): P3; self.action: P1; detail_is_update: P2 | url_name='speaker', namespace='orga'; action='delete', detail_is_update=False | GET ?next=https://evil.com/ | Bỏ qua next; trả reverse('orga:speaker.list') | Đúng như kết quả mong đợi | Pass |
