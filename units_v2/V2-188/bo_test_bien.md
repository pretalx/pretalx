# V2-188 · `UserApiToken.get_endpoint_permissions_display` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 170–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-188-BB-06 | Biên | `len(self.endpoints) == 0` (min) | `self.endpoints = {}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-07 | Biên | `len(self.endpoints["events"]) == 0` (min) | `self.endpoints = {"events": []}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-08 | Cận biên | `len(self.endpoints) == 1`, `len(permissions) == 1` (min+1) | `self.endpoints = {"events": ["list"]}` | `get_endpoint_permissions_display()` | `[("/events", [str(label_list)])]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-09 | Cận biên | `len(self.endpoints) == 2`, `len(permissions) == 2` | `self.endpoints = {"teams": ["list", "create"], "events": ["retrieve", "destroy"]}` | `get_endpoint_permissions_display()` | `[("/teams", [str(label_list), str(label_create)]), ("/events", [str(label_retrieve), str(label_destroy)])]` | Đúng như kết quả mong đợi | Pass |
