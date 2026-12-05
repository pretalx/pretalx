# U134 · `EventPluginSignal.send` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U134_EventPluginSignal_send.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U134-BB-04 | Biên | _is_active từng receiver: số receiver hoạt động 0 | 1 receiver plugin X, event.plugin_list=[] | signal.send(sender=event) | Trả về []; receiver không được gọi | Đúng như kết quả mong đợi | Pass |
| U134-BB-05 | Cận biên | sender: P1; self.receivers / cache: P1; app_cache: P1; _is_active từng receiver: P1 / số receiver hoạt động 1 | app_cache đã có; receiver core 'pretalx.common.r1' trả 'a' | signal.send(sender=event, foo=1) | Trả về [(r1,'a')]; r1 được gọi với signal=signal, sender=event, foo=1 | Đúng như kết quả mong đợi | Pass |
| U134-BB-06 | Cận biên | _is_active từng receiver: số receiver hoạt động 2 | receiver 'pretalx.common.z.recv' và 'pretalx.common.a.recv' (đều thuộc CORE_MODULES) | signal.send(sender=event) | Kết quả 2 phần tử sắp theo (module, tên): 'pretalx.common.a' trước 'pretalx.common.z' | Đúng như kết quả mong đợi | Pass |
