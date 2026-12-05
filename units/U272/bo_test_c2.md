# U272 · `Command.build_room` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 134–144)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U272_Command_build_room.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U272-WB-01 | `START → 1 → EXIT` | for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = lặp; for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = thoát; clr = Sai; clr = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U272-WB-01 | P1 | Kịch bản dựng trong test: splits camel case color and creates room | assert room.name == "Dark Blue2 Room"; assert room.position == 4; assert room.event is cmd.event; … (+1 assert) | for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = lặp; for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = thoát; clr = Sai; clr = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
