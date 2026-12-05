# V2-187 · `UserApiToken.has_endpoint_permission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 110–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_187_UserApiToken_has_endpoint_permission.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `endpoint` | P1: tồn tại trong `self.endpoints`; P2: không tồn tại trong `self.endpoints` | không có | không có biên số – chỉ phân hoạch |
| `method` | P1: `"partial_update"` → quy về `"update"`; P2: ∈ `PERMISSION_CHOICES` (`"list"`, `"retrieve"`, `"create"`, `"update"`, `"destroy"`, `"actions"`); P3: không thuộc `PERMISSION_CHOICES` → quy về `"actions"` | không có | không có biên số – chỉ phân hoạch |
| `self.endpoints[endpoint]` | P1: chứa quyền sau khi chuẩn hóa → `True`; P2: không chứa quyền sau khi chuẩn hóa (hoặc rỗng) → `False` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-187-BB-01 | `endpoint`: P1; `method`: P1; `self.endpoints[endpoint]`: P1 | `self.endpoints = {"submissions": ["update"]}` | `has_endpoint_permission("submissions", "partial_update")` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-02 | `endpoint`: P1; `method`: P1; `self.endpoints[endpoint]`: P2 | `self.endpoints = {"submissions": ["list"]}` | `has_endpoint_permission("submissions", "partial_update")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-03 | `endpoint`: P1; `method`: P2; `self.endpoints[endpoint]`: P1 | `self.endpoints = {"submissions": ["list", "retrieve"]}` | `has_endpoint_permission("submissions", "retrieve")` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-04 | `endpoint`: P1; `method`: P2; `self.endpoints[endpoint]`: P2 | `self.endpoints = {"submissions": ["list"]}` | `has_endpoint_permission("submissions", "destroy")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-05 | `endpoint`: P1; `method`: P3; `self.endpoints[endpoint]`: P1 | `self.endpoints = {"submissions": ["actions"]}` | `has_endpoint_permission("submissions", "custom_action")` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-06 | `endpoint`: P1; `method`: P3; `self.endpoints[endpoint]`: P2 | `self.endpoints = {"submissions": ["list"]}` | `has_endpoint_permission("submissions", "custom_action")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-187-BB-07 | `endpoint`: P2; `method`: P2 | `self.endpoints = {"events": ["list"]}` | `has_endpoint_permission("submissions", "list")` | `False` | Đúng như kết quả mong đợi | Pass |
