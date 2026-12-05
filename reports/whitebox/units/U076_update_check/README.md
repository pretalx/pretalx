# U076 · `update_check`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/update_check.py`](../../../../src/pretalx/common/update_check.py) dòng 65–118 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 5 |
| File test | [`test_common_update_check_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_update_check_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 63  @app.task(name="pretalx.common.update_check")
 64  @scopes_disabled()
 65  def update_check():
 66      gs = GlobalSettings()
 67  
 68      if not gs.settings.update_check_enabled:
 69          return
 70  
 71      if not gs.settings.update_check_id:
 72          gs.settings.set("update_check_id", uuid.uuid4().hex)
 73  
 74      if "runserver" in sys.argv or "devserver" in sys.argv:
 75          gs.settings.set("update_check_last", now())
 76          gs.settings.set("update_check_result", {"error": "development"})
 77          return
 78  
 79      check_payload = {
 80          "id": gs.settings.update_check_id,
 81          "version": pretalx_version,
 82          "python_version": get_python_version(),
 83          "database": get_database_info(),
 84          "events": {
 85              "total": Event.objects.count(),
 86              "public": Event.objects.filter(is_public=True).count(),
 87          },
 88          "plugins": [
 89              {"name": plugin.module, "version": plugin.version}
 90              for plugin in get_all_plugins()
 91          ],
 92      }
 93      try:
 94          response = urllib3.request(
 95              "POST",
 96              "https://pretalx.com/.update_check/",
 97              json=check_payload,
 98              timeout=30,
 99              retries=False,
100          )
101      except urllib3.exceptions.HTTPError:
102          gs.settings.set("update_check_last", now())
103          gs.settings.set("update_check_result", {"error": "unavailable"})
104          return
105  
106      gs.settings.set("update_check_last", now())
107      if response.status != 200:
108          gs.settings.set("update_check_result", {"error": "http_error"})
109          return
110  
111      rdata = response.json()
112      update_available = rdata["version"]["updatable"] or any(
113          plugin["updatable"] for plugin in rdata["plugins"].values()
114      )
115      gs.settings.set("update_check_result_warning", update_available)
116      if update_available and rdata != gs.settings.update_check_result:
117          send_update_notification_email()
118      gs.settings.set("update_check_result", rdata)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L66–68: if not gs.settings.update_check_enabled"}
  B2["L69: return"]
  B3{"L71: if not gs.settings.update_check_id"}
  B4["L72: gs.settings.set(#quot;update_check_id#quot;, uuid.uuid4().hex)"]
  B5{"L74: if 'runserver' in sys.argv or 'devserver' in sys.argv"}
  B6["L75–77: gs.settings.set(#quot;update_… … return"]
  B7{"L79–107: if response.status != 200"}
  B8["L101–104: except urllib3.exceptions.HTT… … return"]
  B9["L108–109: gs.settings.set(#quot;update_… … return"]
  B10{"L111–116: if update_available and rdata != gs.settings.update_check_r…"}
  B11["L117: send_update_notification_email()"]
  B12["L118: gs.settings.set(#quot;update_check_result#quot;, rdata)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B9
  B7 -- Sai --> B10
  B8 --> EXIT
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L68→L69 (Đúng) | U076-WB-05 |
| 2 | L68→L71 (Sai) | U076-WB-04, U076-WB-03, U076-WB-01, U076-WB-02 |
| 3 | L71→L72 (Đúng) | U076-WB-02 |
| 4 | L71→L74 (Sai) | U076-WB-04, U076-WB-03, U076-WB-01 |
| 5 | L74→L75 (Đúng) | U076-WB-02 |
| 6 | L74→L79 (Sai) | U076-WB-04, U076-WB-03, U076-WB-01 |
| 7 | L107→L108 (Đúng) | U076-WB-04 |
| 8 | L107→L111 (Sai) | U076-WB-03, U076-WB-01 |
| 9 | L116→L117 (Đúng) | U076-WB-01 |
| 10 | L116→L118 (Sai) | U076-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U076-WB-01 | rdata={'version': {'updatable': True}, 'plugins': {}}; previous_result=None | expect_email=True; expect_warning=True ¦ assert bool(notified) is expect_email; assert holder.update_check_result_warning is expect_warning; assert holder.update_check_result == rdata | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L117 (Đúng) | Pass |
| U076-WB-02 | Kịch bản dựng trong test: sets id and stops in devserver | assert holder.update_check_id is not None; assert ("update_check_result", {"error": "development"}) in holder.set_calls | L68→L71 (Sai); L71→L72 (Đúng); L74→L75 (Đúng) | Pass |
| U076-WB-03 | rdata={'version': {'updatable': False}, 'plugins': {'p1': {'updatable': True}}}; previous_result={'version': {'updatable': False}, 'plugins': {'p1': {'updatable': True}}} | expect_email=False; expect_warning=True ¦ assert bool(notified) is expect_email; assert holder.update_check_result_warning is expect_warning; assert holder.update_check_result == rdata | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L118 (Sai) | Pass |
| U076-WB-04 | Kịch bản dựng trong test: handles non 200 response | assert ("update_check_result", {"error": "http_error"}) in holder.set_calls | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L108 (Đúng) | Pass |
| U076-WB-05 | Kịch bản dựng trong test: returns early when disabled | assert holder.set_calls == [] | L68→L69 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U076-WB-01: `Unit/whitebox/test_common_update_check_units.py::test_update_check_200_response_branches[rdata0-None-True-True]`
- U076-WB-02: `Unit/whitebox/test_common_update_check_units.py::test_update_check_sets_id_and_stops_in_devserver`
- U076-WB-03: `Unit/whitebox/test_common_update_check_units.py::test_update_check_200_response_branches[rdata1-previous_result1-False-True]`
- U076-WB-04: `Unit/whitebox/test_common_update_check_units.py::test_update_check_handles_non_200_response`
- U076-WB-05: `Unit/whitebox/test_common_update_check_units.py::test_update_check_returns_early_when_disabled`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
