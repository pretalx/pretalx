# U330 · `CachedFile.session_key_for_request` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/file.py` (dòng 44–46)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U330-WB-01 | `START → 1 → EXIT` | L45→thoát hàm (Sai) |
| P2 | U330-WB-02 | `START → 1 → 2 → EXIT` | L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U330-WB-01 | P1 | session_key=None | assert CachedFile.session_key_for_request(request, "export") is None | L45→thoát hàm (Sai) | Pass |
| U330-WB-02 | P2 | Kịch bản dựng trong test: returns salted key when present | assert CachedFile.session_key_for_request(request, "export") == "session-123!export" | L45→L46 (Đúng) | Pass |
