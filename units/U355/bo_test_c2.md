# U355 · `expire_stale_mails_periodic` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/receivers.py` (dòng 15–20)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U355-WB-01 | `START → 2 → EXIT` | L19→thoát hàm (Sai) |
| P2 | U355-WB-02 | `START → 2 → 3 → EXIT` | L19→L20 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U355-WB-01 | P1 | expired_count=0 | assert warnings == [("Expired %d stale queued mails", expired_count)]; assert warnings == [] | L19→thoát hàm (Sai) | Pass |
| U355-WB-02 | P2 | expired_count=3 | assert warnings == [("Expired %d stale queued mails", expired_count)]; assert warnings == [] | L19→L20 (Đúng) | Pass |
