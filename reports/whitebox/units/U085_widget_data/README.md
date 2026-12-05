# U085 · `widget_data`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/widget.py`](../../../../src/pretalx/agenda/views/widget.py) dòng 85–127 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 6 |
| File test | [`test_agenda_widget_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_agenda_widget_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 74  @conditional_cache_page(
 75      60,
 76      key_prefix=version_prefix,
 77      condition=is_public_and_versioned,
 78      server_timeout=5 * 60,
 79      headers={
 80          "Access-Control-Allow-Headers": "authorization,content-type",
 81          "Access-Control-Allow-Origin": "*",
 82      },
 83  )
 84  @csp_exempt()
 85  def widget_data(request, event, version=None):
 86      # Caching this page is tricky: We need the user to occasionally
 87      # ask for new data, and we definitely need to give them new data on schedule
 88      # release. This is because some information can change at any time, not just
 89      # in a new schedule version (like talk titles, speaker info etc).
 90      # So we:
 91      #  - tell the user a relatively short cache time that is safe to completely
 92      #    ignore new data for (1 minute)
 93      #  - simultaneously build a server-side cache that is invalidated on schedule
 94      #    release (by using the schedule version as key prefix), and that we keep
 95      #    around for a longer time (5 minutes), and that will be used for all users
 96      #  - also save a checksum of this server-side cache, and hand it to the client
 97      #    as an eTag, so they can ask for new data without it being too expensive
 98      #    on the server side
 99      # All this can ONLY take place if the schedule *has* a version (never caching
100      # the WIP schedule page), and if anonymous users can see the schedule.
101      event = request.event
102      if request.method == "OPTIONS":
103          response = JsonResponse({})
104          response["Access-Control-Allow-Origin"] = "*"
105          response["Access-Control-Allow-Headers"] = "authorization,content-type"
106          return response
107      if not has_event_access_perm(request, "schedule.view_widget_schedule", event):
108          raise Http404
109  
110      version = version or request.GET.get("v") or ""
111      schedule = None
112      if version and version == "wip":
113          if not has_event_access_perm(request, "schedule.orga_view_schedule", event):
114              raise Http404
115          schedule = request.event.wip_schedule
116      elif version:
117          schedule = event.schedules.filter(version__iexact=version).first()
118  
119      schedule = schedule or event.current_schedule
120      if not schedule:
121          raise Http404
122  
123      result = build_widget_data(schedule, all_talks=not schedule.version)
124      response = JsonResponse(result, encoder=I18nJSONEncoder)
125      response["Access-Control-Allow-Headers"] = "authorization,content-type"
126      response["Access-Control-Allow-Origin"] = "*"
127      return response
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L101–102: if request.method == 'OPTIONS'"}
  B2["L103–106: response = JsonResponse({}) … return response"]
  B3{"L107: if not has_event_access_perm(request, 'schedule.view_widget…"}
  B4["L108: raise Http404"]
  B5{"L110–112: if version and version == 'wip'"}
  B6{"L113: if not has_event_access_perm(request, 'schedule.orga_view_s…"}
  B7["L114: raise Http404"]
  B8["L115: schedule = request.event.wip_schedule"]
  B9{"L116: if version"}
  B10["L117: schedule = event.schedules.filter(version__iexact=version).…"]
  B11{"L119–120: if not schedule"}
  B12["L121: raise Http404"]
  B13["L123–127: result = build_widget_data(sc… … return response"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B9
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B11
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L102→L103 (Đúng) | U085-WB-03 |
| 2 | L102→L107 (Sai) | U085-WB-02, U085-WB-06, U085-WB-05, U085-WB-01, U085-WB-04 |
| 3 | L107→L108 (Đúng) | U085-WB-04 |
| 4 | L107→L110 (Sai) | U085-WB-02, U085-WB-06, U085-WB-05, U085-WB-01 |
| 5 | L112→L113 (Đúng) | U085-WB-02, U085-WB-05 |
| 6 | L112→L116 (Sai) | U085-WB-06, U085-WB-01 |
| 7 | L113→L114 (Đúng) | U085-WB-05 |
| 8 | L113→L115 (Sai) | U085-WB-02 |
| 9 | L116→L117 (Đúng) | U085-WB-01 |
| 10 | L116→L119 (Sai) | U085-WB-06 |
| 11 | L120→L121 (Đúng) | U085-WB-01 |
| 12 | L120→L123 (Sai) | U085-WB-02, U085-WB-06 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U085-WB-01 | Kịch bản dựng trong test: raises 404 when no schedule found | ném Http404 | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L117 (Đúng); L120→L121 (Đúng) | Pass |
| U085-WB-02 | Kịch bản dựng trong test: wip uses wip schedule and all talks | assert response.status_code == 200; assert json.loads(response.content) == {"talks": ["a"]}; assert response["Access-Control-Allow-Origin"] == "*"; … (+2 assert) | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L115 (Sai); L120→L123 (Sai) | Pass |
| U085-WB-03 | Kịch bản dựng trong test: options returns cors preflight | assert response.status_code == 200; assert json.loads(response.content) == {}; assert response["Access-Control-Allow-Origin"] == "*"; … (+1 assert) | L102→L103 (Đúng) | Pass |
| U085-WB-04 | Kịch bản dựng trong test: raises 404 without widget permission | ném Http404 | L102→L107 (Sai); L107→L108 (Đúng) | Pass |
| U085-WB-05 | Kịch bản dựng trong test: wip raises 404 without orga permission | ném Http404 | L102→L107 (Sai); L107→L110 (Sai); L112→L113 (Đúng); L113→L114 (Đúng) | Pass |
| U085-WB-06 | Kịch bản dựng trong test: without version falls back to current schedule | assert response.status_code == 200; assert calls == [(current_schedule, False)] | L102→L107 (Sai); L107→L110 (Sai); L112→L116 (Sai); L116→L119 (Sai); L120→L123 (Sai) | Pass |

Test tương ứng (pytest node id):

- U085-WB-01: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_raises_404_when_no_schedule_found`
- U085-WB-02: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_wip_uses_wip_schedule_and_all_talks`
- U085-WB-03: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_options_returns_cors_preflight`
- U085-WB-04: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_raises_404_without_widget_permission`
- U085-WB-05: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_wip_raises_404_without_orga_permission`
- U085-WB-06: `Unit/whitebox/test_agenda_widget_units.py::test_widget_data_without_version_falls_back_to_current_schedule`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
