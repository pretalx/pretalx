# U288 · `VerifyView.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 83–87)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U288_VerifyView_get_success_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user == user | P1: cùng user; P2: khác user/anonymous | - | không có biên số – chỉ phân hoạch |
| session['verification_next'] | P1: có URL; P2: thiếu hoặc rỗng -> dùng target | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U288-BB-01 | request.user == user: P1; session['verification_next']: P1 | request.user=u; session['verification_next']='/orga/event/demo/' | get_success_url(u) | Trả về '/orga/event/demo/'; khóa verification_next bị xóa khỏi session | Đúng như kết quả mong đợi | Pass |
| U288-BB-02 | session['verification_next']: P2 | request.user=u; session['verification_next']='' | get_success_url(u) | Trả về reverse('orga:event.list'); khóa bị pop | Đúng như kết quả mong đợi | Pass |
| U288-BB-03 | request.user == user: P2 | request.user=AnonymousUser; session có verification_next | get_success_url(u) | Trả về reverse('orga:login') + '?next=' + quote(reverse('orga:event.list')); session không bị pop | Đúng như kết quả mong đợi | Pass |
