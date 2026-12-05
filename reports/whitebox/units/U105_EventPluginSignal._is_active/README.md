# U105 · `EventPluginSignal._is_active`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/signals.py`](../../../../src/pretalx/common/signals.py) dòng 40–58 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U105_EventPluginSignal__is_active.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
39      @staticmethod
40      def _is_active(sender, receiver):
41          # Find the Django application this belongs to
42          searchpath = receiver.__module__
43          core_module = any(searchpath.startswith(cm) for cm in settings.CORE_MODULES)
44          # Only fire receivers from active plugins and core modules
45          if core_module:
46              return True
47          # Short out on events without plugins
48          if sender and not sender.plugin_list:
49              return False
50          if sender:
51              app = None
52              while True:
53                  app = app_cache.get(searchpath)
54                  if "." not in searchpath or app:
55                      break
56                  searchpath, _ = searchpath.rsplit(".", 1)
57              return app and app.name in sender.plugin_list
58          return False
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L42–45: if core_module"}
  B2["L46: return True"]
  B3{"L48: if sender and (not sender.plugin_list)"}
  B4["L49: return False"]
  B5{"L50: if sender"}
  B6["L51: app = None"]
  B7{"L52–54: if '.' not in searchpath or app"}
  B8["L55–57: break … return app and app.name in se…"]
  B9["L56: searchpath, _ = searchpath.rsplit(#quot;.#quot;, 1)"]
  B10["L58: return False"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B10
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> B7
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L45→L46 (Đúng) | U105-WB-03 |
| 2 | L45→L48 (Sai) | U105-WB-01, U105-WB-02 |
| 3 | L48→L49 (Đúng) | U105-WB-02 |
| 4 | L48→L50 (Sai) | U105-WB-01, U105-WB-02 |
| 5 | L50→L51 (Đúng) | U105-WB-01 |
| 6 | L50→L58 (Sai) | U105-WB-02 |
| 7 | L54→L55 (Đúng) | U105-WB-01 |
| 8 | L54→L56 (Sai) | U105-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U105-WB-01 | Kịch bản dựng trong test: resolves plugin from app cache by parent module | assert EventPluginSignal._is_active( SimpleNamespace(plugin_list=["my_plugin"]), receiver ) is True; assert EventPluginSignal._is_active( SimpleNamespace(plugin_list=["other_plugin"]), receiver ) is False | L45→L48 (Sai); L48→L50 (Sai); L50→L51 (Đúng); L54→L55 (Đúng); L54→L56 (Sai) | Pass |
| U105-WB-02 | Kịch bản dựng trong test: returns false when sender has no plugins or is none | assert EventPluginSignal._is_active(None, receiver) is False; assert ( EventPluginSignal._is_active(SimpleNamespace(plugin_list=[]), receiver) is False ) | L45→L48 (Sai); L48→L49 (Đúng); L48→L50 (Sai); L50→L58 (Sai) | Pass |
| U105-WB-03 | Kịch bản dựng trong test: returns true for core module | assert EventPluginSignal._is_active(None, receiver) is True | L45→L46 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U105-WB-01: `Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_resolves_plugin_from_app_cache_by_parent_module`
- U105-WB-02: `Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_returns_false_when_sender_has_no_plugins_or_is_none`
- U105-WB-03: `Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_returns_true_for_core_module`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
