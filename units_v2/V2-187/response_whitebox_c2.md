# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-187` (`UserApiToken.has_endpoint_permission`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 110–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_187_UserApiToken_has_endpoint_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-187-WB-01 | `START → 1 → 2 → 5 → EXIT` | L111→L113 (Đúng) |
| P2 | V2-187-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L111→L114 (Sai); L114→L115 (Đúng) |
| P3 | V2-187-WB-03 | `START → 1 → 3 → 5 → EXIT` | L111→L114 (Sai); L114→L116 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-187-WB-01 | P1 | `test_V2_187_C2_01_partial_update_branch` | token = SimpleNamespace(endpoints={'events': ['update']}) | assert UserApiToken.has_endpoint_permission(token, 'events', 'partial_update') is True | L111→L113 (Đúng) | Pass |
| V2-187-WB-02 | P2 | `test_V2_187_C2_02_unknown_method_maps_to_actions` | token = SimpleNamespace(endpoints={'events': ['actions']}) | assert UserApiToken.has_endpoint_permission(token, 'events', 'accept') is True | L111→L114 (Sai); L114→L115 (Đúng) | Pass |
| V2-187-WB-03 | P3 | `test_V2_187_C2_03_known_permission_choice` | token = SimpleNamespace(endpoints={'events': ['create']}) | assert UserApiToken.has_endpoint_permission(token, 'events', 'create') is True; assert UserApiToken.has_endpoint_permission(token, 'events', 'destroy') is False | L111→L114 (Sai); L114→L116 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_187_UserApiToken_has_endpoint_permission.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_187_UserApiToken_has_endpoint_permission.py
"""V2-187 · UserApiToken.has_endpoint_permission — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace

from pretalx.person.models.auth_token import UserApiToken


def test_V2_187_C2_01_partial_update_branch():
    # Phủ L111->L113 (Đúng)
    token = SimpleNamespace(endpoints={"events": ["update"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "partial_update") is True


def test_V2_187_C2_02_unknown_method_maps_to_actions():
    # Phủ L111->L114 (Sai) và L114->L115 (Đúng)
    token = SimpleNamespace(endpoints={"events": ["actions"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "accept") is True


def test_V2_187_C2_03_known_permission_choice():
    # Phủ L111->L114 (Sai) và L114->L116 (Sai)
    token = SimpleNamespace(endpoints={"events": ["create"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "create") is True
    assert UserApiToken.has_endpoint_permission(token, "events", "destroy") is False
```
