# V2-375 · `Room.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/room.py` (dòng 122–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_375_Room_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-375-WB-01 | `START → 1 → EXIT` | L124→thoát hàm (Sai) |
| P2 | V2-375-WB-02 | `START → 1 → 2 → EXIT` | L124→L125 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-375-WB-01 | P1 | `test_V2_375_C2_branch_L124_false_returns_none` | Gọi `test_V2_375_C2_branch_L124_false_returns_none` | assert room.clean() is None | L124→thoát hàm (Sai) | Pass |
| V2-375-WB-02 | P2 | `test_V2_375_C2_branch_L124_true_raises_validation_error` | room, super_clean = _make_room(monkeypatch, hidden=True, pk=10, is_in_use=True); room.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); super_clean.assert_called_once_with(); assert exc_info.value.message_dict == {'hidden': [str(ROOM_IN_USE_ERROR)]} | L124→L125 (Đúng) | Pass |
