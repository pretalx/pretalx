# U328 · `SessionValidityMiddleware.__call__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 64–65)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U328_SessionValidityMiddleware___call.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kết quả _gate(request) | P1: None (không phải orga url / user ẩn danh / URL miễn / session hợp lệ); P2: response (login redirect, 401 JSON, redirect reauth) | - | không có biên số – chỉ phân hoạch |
| trạng thái session | P1: hợp lệ; P2: SessionReauthRequiredError; P3: SessionInvalidError | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U328-BB-01 | kết quả _gate(request): P1; trạng thái session: P1 | request.is_orga_url=True; user orga đăng nhập, session còn hạn | GET /orga/event/ | _gate trả None; get_response được gọi đúng 1 lần; trả response 200 của nó | Đúng như kết quả mong đợi | Pass |
| U328-BB-02 | kết quả _gate(request): P2; trạng thái session: P3 | request.is_orga_url=True; user đăng nhập; mock assert_session_valid ném SessionInvalidError | GET /orga/event/ | logout(request) được gọi; trả redirect tới login có ?next=/orga/event/; get_response KHÔNG được gọi | Đúng như kết quả mong đợi | Pass |
| U328-BB-03 | kết quả _gate(request): P2; trạng thái session: P2 | request.is_orga_url=True; user đăng nhập; mock assert_session_valid ném SessionReauthRequiredError | GET /orga/event/ | Trả redirect 302 tới '/orga/reauth/?next=/orga/event/' (reverse('orga:user.reauth') + quote(next), quote giữ nguyên '/'); get_response KHÔNG được gọi | Đúng như kết quả mong đợi | Pass |
