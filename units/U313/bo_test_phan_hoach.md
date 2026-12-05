# U313 · `SignupMixin.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 319–326)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U313_SignupMixin_dispatch.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user.is_authenticated | P1: True | P2: False (anonymous) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U313-BB-01 | request.user.is_authenticated: P1 | user đã đăng nhập; submission công khai code 'ABC' | request.user=user | Gọi super().dispatch, trả về response của view (không redirect login) | Đúng như kết quả mong đợi | Pass |
| U313-BB-02 | request.user.is_authenticated: P2 | submission code 'ABC' công khai | request.user=AnonymousUser | Redirect 302 tới URL login của event với next = submission.urls.public kèm '#signup' (trong tham số next, '#' được mã hoá thành %23) | Đúng như kết quả mong đợi | Pass |
