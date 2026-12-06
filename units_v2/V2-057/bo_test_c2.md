# V2-057 · `EventPluginSignal.send_robust` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_057_EventPluginSignal_send_robust.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-057-WB-01 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |
| P2 | V2-057-WB-02 | `START → 1 → 3 → 4 → EXIT` | L101→L104 (Sai); L105→L109 (Đúng) |
| P3 | V2-057-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 12 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) |
| P4 | V2-057-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 12 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → 10 → 7 → 12 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 7 → 12 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-057-WB-01 | P1 | `test_c2_invalid_sender_raises` | sig = SimpleNamespace(receivers=[], sender_receivers_cache={}); EventPluginSignal.send_robust(sig, sender=123) | Ném ngoại lệ (pytest.raises(ValueError)) | L101→L102 (Đúng) | Pass |
| V2-057-WB-02 | P2 | `test_c2_no_receivers_early_return` | ev = _make_event(); sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={ev: NO_RECEIVERS}) | assert EventPluginSignal.send_robust(sig, sender=ev) == [] | L101→L104 (Sai); L105→L109 (Đúng) | Pass |
| V2-057-WB-03 | P3 | `test_c2_empty_cache_and_zero_live_receivers` | called = []; sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={}, get_live_receivers… | assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []; assert called == [1] | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) | Pass |
| V2-057-WB-04 | P4 | `test_c2_populated_cache_and_active_inactive_error_receivers` | sig = SimpleNamespace(receivers=[ok_r, err_r, skip_r], sender_receivers_cache={}, get_liv…; res = EventPluginSignal.send_robust(sig, sender=_make_event()) | assert len(res) == 2; assert res[0][0] is err_r and isinstance(res[0][1], ZeroDivisionError); assert res[1] == (ok_r, 42) | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) | Pass |
