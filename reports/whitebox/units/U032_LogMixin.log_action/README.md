# U032 · `LogMixin.log_action`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/mixins.py`](../../../../src/pretalx/common/models/mixins.py) dòng 71–120 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 23 nút, E = 32 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 32 − 23 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 8 |
| File test | [`test_common_models_mixins_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_models_mixins_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 71      def log_action(
 72          self,
 73          action,
 74          data=None,
 75          person=None,
 76          orga=False,
 77          content_object=None,
 78          old_data=None,
 79          new_data=None,
 80      ):
 81          if self._state.adding or not isinstance(self.pk, int):
 82              return
 83  
 84          if action.startswith("."):
 85              if self.log_prefix:
 86                  action = f"{self.log_prefix}{action}"
 87              else:
 88                  return
 89  
 90          if old_data is not None or new_data is not None:
 91              from pretalx.common.log import compute_log_changes  # noqa: PLC0415 -- thin method
 92  
 93              changes = compute_log_changes(
 94                  drop_sensitive_keys(old_data), drop_sensitive_keys(new_data)
 95              )
 96              if not changes and not data:
 97                  return
 98              if changes:
 99                  if data is None:
100                      data = {}
101                  data["changes"] = changes
102  
103          if data:
104              if not isinstance(data, dict):
105                  raise TypeError(
106                      f"Logged data should always be a dictionary, not {type(data)}."
107                  )
108              for key in data:
109                  if is_sensitive_key(key):
110                      data[key] = "********" if data[key] else data[key]
111              data = json_roundtrip(data)
112  
113          return ActivityLog.objects.create(
114              person=person,
115              content_object=content_object or self,
116              action_type=action,
117              data=data,
118              is_orga_action=orga,
119              **self._log_event_kwargs(),
120          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L81: if self._state.adding or not isinstance(self.pk, int)"}
  B2["L82: return"]
  B3{"L84: if action.startswith('.')"}
  B4{"L85: if self.log_prefix"}
  B5["L86: action = f#quot;{self.log_prefix}{action}#quot;"]
  B6["L88: return"]
  B7["L90: if old_data is not None or new_data is not None:"]
  B8{"L93–96: if not changes and (not data)"}
  B9["L97: return"]
  B10{"L98: if changes"}
  B11{"L99: if data is None"}
  B12["L100: data = {}"]
  B13["L101: data[#quot;changes#quot;] = changes"]
  B14{"L103: if data"}
  B15{"L104: if not isinstance(data, dict)"}
  B16["L105: raise TypeError("]
  B17{"L108: for key in data"}
  B18{"L109: if is_sensitive_key(key)"}
  B19["L110: data[key] = #quot;********#quot; if data[key] else data[key]"]
  B20["L111: data = json_roundtrip(data)"]
  B21["L113: return ActivityLog.objects.create("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B7
  B6 --> EXIT
  B7 --> B14
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B14
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B21
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> EXIT
  B17 -- lặp --> B18
  B17 -- thoát vòng lặp --> B20
  B18 -- Sai --> B17
  B18 -- Đúng --> B19
  B19 --> B17
  B20 --> B21
  B21 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L81→L82 (Đúng) | U032-WB-06 |
| 2 | L81→L84 (Sai) | U032-WB-03, U032-WB-02, U032-WB-07, U032-WB-01, U032-WB-05, U032-WB-08, U032-WB-04 |
| 3 | L84→L85 (Đúng) | U032-WB-01, U032-WB-05, U032-WB-04 |
| 4 | L84→L90 (Sai) | U032-WB-03, U032-WB-02, U032-WB-07, U032-WB-08 |
| 5 | L85→L86 (Đúng) | U032-WB-01, U032-WB-05 |
| 6 | L85→L88 (Sai) | U032-WB-04 |
| 7 | L96→L97 (Đúng) | U032-WB-05 |
| 8 | L96→L98 (Sai) | U032-WB-02, U032-WB-07, U032-WB-01 |
| 9 | L98→L103 (Sai) | U032-WB-07 |
| 10 | L98→L99 (Đúng) | U032-WB-02, U032-WB-01 |
| 11 | L99→L100 (Đúng) | U032-WB-01 |
| 12 | L99→L101 (Sai) | U032-WB-02 |
| 13 | L103→L104 (Đúng) | U032-WB-03, U032-WB-02, U032-WB-07, U032-WB-01 |
| 14 | L103→L113 (Sai) | U032-WB-08 |
| 15 | L104→L105 (Đúng) | U032-WB-03 |
| 16 | L104→L108 (Sai) | U032-WB-02, U032-WB-07, U032-WB-01 |
| 17 | L108→L109 (lặp) | U032-WB-02, U032-WB-07, U032-WB-01 |
| 18 | L108→L111 (thoát vòng lặp) | U032-WB-02, U032-WB-07, U032-WB-01 |
| 19 | L109→L108 (Sai) | U032-WB-02, U032-WB-07, U032-WB-01 |
| 20 | L109→L110 (Đúng) | U032-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U032-WB-01 | Kịch bản dựng trong test: creates log with changes when data is none | assert result == "log-entry"; assert len(created) == 1; assert created[0]["action_type"] == "dummy.item.update"; … (+3 assert) | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L98 (Sai); L98→L99 (Đúng); L99→L100 (Đúng); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |
| U032-WB-02 | Kịch bản dựng trong test: merges changes into existing data and masks sensitive keys | assert created[0]["action_type"] == "custom.action"; assert created[0]["content_object"] is content; assert created[0]["data"] == { "password": "********", "empty_secret": "", "note": "ok", "changes": {"title": ["a", "b"]}, } | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L99 (Đúng); L99→L101 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai); L109→L110 (Đúng) | Pass |
| U032-WB-03 | Kịch bản dựng trong test: raises type error for non dict data | ném TypeError | L81→L84 (Sai); L84→L90 (Sai); L103→L104 (Đúng); L104→L105 (Đúng) | Pass |
| U032-WB-04 | Kịch bản dựng trong test: returns early for relative action without prefix | assert obj.log_action(".create") is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L88 (Sai) | Pass |
| U032-WB-05 | Kịch bản dựng trong test: returns early when diff has no changes and no data | assert obj.log_action(".update", old_data={"a": 1}, new_data={"a": 1}) is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L97 (Đúng) | Pass |
| U032-WB-06 | adding=False; pk=None | assert obj.log_action("dummy.create") is None; assert created == [] | L81→L82 (Đúng) | Pass |
| U032-WB-07 | Kịch bản dựng trong test: with empty changes and truthy data skips changes key | assert created[0]["data"] == {"note": "kept"} | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L103 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |
| U032-WB-08 | Kịch bản dựng trong test: without data or diff creates log with none data | assert result == "log-entry"; assert created[0]["data"] is None | L81→L84 (Sai); L84→L90 (Sai); L103→L113 (Sai) | Pass |

Test tương ứng (pytest node id):

- U032-WB-01: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_creates_log_with_changes_when_data_is_none`
- U032-WB-02: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_merges_changes_into_existing_data_and_masks_sensitive_keys`
- U032-WB-03: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_raises_type_error_for_non_dict_data`
- U032-WB-04: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_returns_early_for_relative_action_without_prefix`
- U032-WB-05: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_returns_early_when_diff_has_no_changes_and_no_data`
- U032-WB-06: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_returns_early_when_unsaved_or_non_int_pk[False-None]`
- U032-WB-07: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_with_empty_changes_and_truthy_data_skips_changes_key`
- U032-WB-08: `Unit/whitebox/test_common_models_mixins_units.py::test_log_action_without_data_or_diff_creates_log_with_none_data`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
