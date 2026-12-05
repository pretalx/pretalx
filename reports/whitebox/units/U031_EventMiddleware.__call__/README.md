# U031 · `EventMiddleware.__call__`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/event.py`](../../../../src/pretalx/common/middleware/event.py) dòng 59–112 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 17 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 23 − 17 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 6 |
| File test | [`test_common_middleware_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_middleware_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 59      def __call__(self, request):
 60          host = self.get_host(request)
 61          request.host, request.port = split_domain_port(host)
 62          request.uses_custom_domain = False
 63          request.event = None
 64  
 65          try:
 66              url = resolve(request.path_info)
 67          except Resolver404:
 68              # Try to attach the domain to use it for themeing the error page.
 69              self._attach_event_from_path(request)
 70              raise
 71  
 72          request.is_orga_url = "orga" in url.namespaces or (
 73              "plugins" in url.namespaces and request.path.startswith("/orga/")
 74          )
 75  
 76          self._attach_event(request, url)
 77          if response := self._handle_domain(request, url, host):
 78              return response
 79  
 80          self._select_locale(request)
 81  
 82          if (
 83              request.event
 84              and url.namespaces
 85              and url.namespaces[0] == "plugins"
 86              and len(url.namespaces) > 1
 87          ):
 88              plugin = url.namespaces[1]
 89              app = apps.get_app_config(plugin)
 90              visible = getattr(app.PretalxPluginMeta, "visible", True)
 91              if visible and plugin not in request.event.plugin_list:
 92                  raise Http404
 93  
 94          is_exempt = (
 95              url.url_name in ("export", "event.css", "widget.messages")
 96              if "agenda" in url.namespaces
 97              else request.path.startswith("/api/")
 98          )
 99  
100          if request.is_orga_url:
101              response = self._handle_orga_url(request, url)
102              if response:
103                  return self._update_csp(request, response)
104          if request.event:
105              with scope(event=request.event):
106                  response = self.get_response(request)
107          else:
108              response = self.get_response(request)
109  
110          if is_exempt and "Access-Control-Allow-Origin" not in response:
111              response["Access-Control-Allow-Origin"] = "*"
112          return self._update_csp(request, response)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L60–77: if (response := self._handle_domain(request, url, host))"}
  B2["L67–70: except Resolver404: … raise"]
  B3["L78: return response"]
  B4{"L80–82: if request.event and url.namespaces and (url.namespaces[0] …"}
  B5{"L88–91: if visible and plugin not in request.event.plugin_list"}
  B6["L92: raise Http404"]
  B7{"L94–100: if request.is_orga_url"}
  B8{"L101–102: if response"}
  B9["L103: return self._update_csp(request, response)"]
  B10{"L104: if request.event"}
  B11["L105–106: with scope(event=request.even… … response = self.get_response(…"]
  B12["L108: response = self.get_response(request)"]
  B13{"L110: if is_exempt and 'Access-Control-Allow-Origin' not in respo…"}
  B14["L111: response[#quot;Access-Control-Allow-Origin#quot;] = #quot;*#quot;"]
  B15["L112: return self._update_csp(request, response)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B3
  B1 -- Sai --> B4
  B2 --> EXIT
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B10
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L77→L78 (Đúng) | U031-WB-05 |
| 2 | L77→L80 (Sai) | U031-WB-06, U031-WB-03, U031-WB-04, U031-WB-02, U031-WB-01 |
| 3 | L82→L88 (Đúng) | U031-WB-04, U031-WB-02 |
| 4 | L82→L94 (Sai) | U031-WB-06, U031-WB-03, U031-WB-01 |
| 5 | L91→L92 (Đúng) | U031-WB-04 |
| 6 | L91→L94 (Sai) | U031-WB-02 |
| 7 | L100→L101 (Đúng) | U031-WB-03, U031-WB-01 |
| 8 | L100→L104 (Sai) | U031-WB-06, U031-WB-02 |
| 9 | L102→L103 (Đúng) | U031-WB-03 |
| 10 | L102→L104 (Sai) | U031-WB-01 |
| 11 | L104→L105 (Đúng) | U031-WB-02, U031-WB-01 |
| 12 | L104→L108 (Sai) | U031-WB-06 |
| 13 | L110→L111 (Đúng) | U031-WB-01 |
| 14 | L110→L112 (Sai) | U031-WB-06, U031-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U031-WB-01 | Kịch bản dựng trong test: orga url none with event scope and exempt cors | assert result is resp; assert scoped == [{"event": ev}]; assert result["Access-Control-Allow-Origin"] == "*" | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) | Pass |
| U031-WB-02 | Kịch bản dựng trong test: plugin visible and non exempt preserves existing cors | assert result["Access-Control-Allow-Origin"] == "https://custom.example" | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) | Pass |
| U031-WB-03 | Kịch bản dựng trong test: orga url early response updates csp | assert result is orga_resp; assert csp_calls == [orga_resp] | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) | Pass |
| U031-WB-04 | Kịch bản dựng trong test: plugin visibility check raises 404 when not in event plugins | ném Http404 | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) | Pass |
| U031-WB-05 | Kịch bản dựng trong test: returns early on domain redirect | assert mw(request) is early_resp | L77→L78 (Đúng) | Pass |
| U031-WB-06 | Kịch bản dựng trong test: without event and non orga calls get response directly | assert result is resp; assert "Access-Control-Allow-Origin" not in result | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) | Pass |

Test tương ứng (pytest node id):

- U031-WB-01: `Unit/whitebox/test_common_middleware_event_units.py::test_call_orga_url_none_with_event_scope_and_exempt_cors`
- U031-WB-02: `Unit/whitebox/test_common_middleware_event_units.py::test_call_plugin_visible_and_non_exempt_preserves_existing_cors`
- U031-WB-03: `Unit/whitebox/test_common_middleware_event_units.py::test_call_orga_url_early_response_updates_csp`
- U031-WB-04: `Unit/whitebox/test_common_middleware_event_units.py::test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins`
- U031-WB-05: `Unit/whitebox/test_common_middleware_event_units.py::test_call_returns_early_on_domain_redirect`
- U031-WB-06: `Unit/whitebox/test_common_middleware_event_units.py::test_call_without_event_and_non_orga_calls_get_response_directly`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
