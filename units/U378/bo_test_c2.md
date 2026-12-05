# U378 · `SpeakerDetail.mails` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 162–170)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U378-WB-01 | `START → 1 → 3 → EXIT` | L163→L165 (Sai) |
| P2 | U378-WB-02 | `START → 1 → 2 → EXIT` | L163→L164 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U378-WB-01 | P1 | Kịch bản dựng trong test: speaker detail mails filters sent mails when history visible | assert result == "sent-qs"; assert queued_mails.calls == [ ("filter", {"to_speakers": speaker_obj}), ("filter", {"state": speaker_views.QueuedMailStates.SENT}), ("distinct",), ("order_by", ("-sent",)), ] | L163→L165 (Sai) | Pass |
| U378-WB-02 | P2 | Kịch bản dựng trong test: speaker detail mails returns empty when history hidden | assert result == "none-qs"; assert queued_mails.calls == [("none",)] | L163→L164 (Đúng) | Pass |
