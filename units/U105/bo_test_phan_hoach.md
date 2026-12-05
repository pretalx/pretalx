# U105 · `EventPluginSignal._is_active` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/signals.py` (dòng 40–58)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U105_EventPluginSignal__is_active.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| receiver.__module__ | P1: bắt đầu bằng module trong CORE_MODULES → True; P2: module plugin có trong app_cache (trực tiếp hoặc qua module cha) | P3: module không thuộc app nào | không có biên số – chỉ phân hoạch |
| sender | P1: Event có plugin_list khác rỗng | P2: None → False (non-core); P3: plugin_list rỗng → False | không có biên số – chỉ phân hoạch |
| Input [sender, receiver] → app.name ∈ sender.plugin_list | P1: có → True | P2: không → False | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U105-BB-01 | receiver.__module__: P1; sender: P1 | receiver.__module__='pretalx.orga.receivers'; event.plugin_list=['x'] | _is_active(sender=event, receiver) | Trả về True | Đúng như kết quả mong đợi | Pass |
| U105-BB-02 | receiver.__module__: P2; sender: P1; app.name ∈ sender.plugin_list: P1 | app_cache có 'pretalx_pages'; event.plugin_list=['pretalx_pages']; module='pretalx_pages.signals.sub' | _is_active(event, receiver) | Trả về True (dò lên module cha 'pretalx_pages') | Đúng như kết quả mong đợi | Pass |
| U105-BB-03 | sender: P2 | receiver.__module__='pretalx_pages.signals' | _is_active(None, receiver) | Trả về False | Đúng như kết quả mong đợi | Pass |
| U105-BB-04 | sender: P3 | event.plugin_list=[]; receiver plugin 'pretalx_pages.signals' | _is_active(event, receiver) | Trả về False | Đúng như kết quả mong đợi | Pass |
| U105-BB-05 | app.name ∈ sender.plugin_list: P2 | app_cache có 'pretalx_pages'; event.plugin_list=['other_plugin'] | _is_active(event, receiver pretalx_pages) | Trả về False | Đúng như kết quả mong đợi | Pass |
| U105-BB-06 | receiver.__module__: P3 | module='foo.bar' không có trong app_cache; plugin_list=['x'] | _is_active(event, receiver) | Trả về giá trị falsy (None) — receiver không được gọi | Đúng như kết quả mong đợi | Pass |
