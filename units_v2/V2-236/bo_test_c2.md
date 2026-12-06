# V2-236 · `url_info` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_236_url_info.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-236-WB-01 | `START → 1 → 2 → 4 → EXIT` | L26→L31 (Đúng) |
| P2 | V2-236-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L26→L31 (Đúng) |
| P3 | V2-236-WB-03 | `START → 1 → 5 → EXIT` | L26→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-236-WB-01 | P1 | `test_V2_236_C2_branch_L26_true_resolve_ok` | req = SimpleNamespace(resolver_match=SimpleNamespace(namespaces=['orga']), user=SimpleNam… | assert cp.url_info(req) == {'url_name': 'orga.home'} | L26→L31 (Đúng) | Pass |
| V2-236-WB-02 | P2 | `test_V2_236_C2_branch_L26_true_resolve_http404` | req = SimpleNamespace(resolver_match=SimpleNamespace(namespaces=['plugins']), user=Simple… | assert cp.url_info(req) == {'url_name': ''} | L26→L31 (Đúng) | Pass |
| V2-236-WB-03 | P3 | `test_V2_236_C2_branch_L26_false_returns_empty` | req = SimpleNamespace(resolver_match=None, user=SimpleNamespace(is_anonymous=False), path… | assert cp.url_info(req) == {} | L26→L36 (Sai) | Pass |
