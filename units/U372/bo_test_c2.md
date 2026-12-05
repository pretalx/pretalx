# U372 · `EventReviewSettings.scores_formset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/event.py` (dòng 423–439)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U372_EventReviewSettings_scores_formset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U372-WB-01 | `START → 1 → EXIT` | self.request.method == "POST" = Sai |
| P2 | U372-WB-02 | `START → 1 → EXIT` | self.request.method == "POST" = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U372-WB-01 | P1 | method='GET' | assert result == "formset-instance"; assert captured["filter"] == {"event": event}; assert captured["select_related"] == ("event",); … (+2 assert) | self.request.method == "POST" = Sai | Pass |
| U372-WB-02 | P2 | method='POST' | assert result == "formset-instance"; assert captured["filter"] == {"event": event}; assert captured["select_related"] == ("event",); … (+2 assert) | self.request.method == "POST" = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
