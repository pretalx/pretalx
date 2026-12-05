# U102 · `ScheduleView.get`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/schedule.py`](../../../../src/pretalx/agenda/views/schedule.py) dòng 143–172 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 14 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (đồ thị có P = 2 thành phần rời: E − N + 2P = 7) |
| Nhánh C2 | 10/10 |
| Số test case | 5 |
| File test | [`test_U102_ScheduleView_get.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U102_ScheduleView_get.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
143      def get(self, request, **kwargs):
144          accept_header = request.headers.get("Accept") or ""
145  
146          if getattr(self, "is_html_export", False):  # pragma: no cover
147              # set only by the export_schedule_html management command
148              return super().get(request, **kwargs)
149  
150          # No Accept header or just "*/*" (curl's default) - return text
151          if not accept_header or accept_header.strip() == "*/*":
152              return self.get_text(request, **kwargs)
153  
154          # Anything else listing "*/*" or HTML explicitly
155          if request.accepts("text/html"):
156              return super().get(request, **kwargs)
157  
158          if request.accepts("text/plain"):
159              return self.get_text(request, **kwargs)
160  
161          export_headers = {
162              "frab_xml": ["application/xml", "text/xml"],
163              "frab_json": ["application/json"],
164          }
165          for url_name, headers in export_headers.items():
166              if any(request.accepts(header) for header in headers):
167                  target_url = getattr(self.request.event.urls, url_name).full()
168                  response = HttpResponseRedirect(target_url)
169                  response.status_code = 303
170                  return response
171  
172          return super().get(request, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L144: accept_header = request.headers.get(#quot;Accept#quot;) or #quot;#quot;"]
  B2{"L151: if not accept_header or accept_header.strip() == '*/*'"}
  B3["L152: return self.get_text(request, **kwargs)"]
  B4{"L155: if request.accepts('text/html')"}
  B5["L156: return super().get(request, **kwargs)"]
  B6{"L158: if request.accepts('text/plain')"}
  B7["L159: return self.get_text(request, **kwargs)"]
  B8["L161: export_headers = {"]
  B9{"L165: for (url_name, headers) in export_headers.items()"}
  B10{"L166: if any((request.accepts(header) for header in headers))"}
  B11["L167–170: target_url = getattr(self.req… … return response"]
  B12["L172: return super().get(request, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B12
  B10 -- Sai --> B9
  B10 -- Đúng --> B11
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L151→L152 (Đúng) | U102-WB-04 |
| 2 | L151→L155 (Sai) | U102-WB-05, U102-WB-03, U102-WB-01, U102-WB-02 |
| 3 | L155→L156 (Đúng) | U102-WB-02 |
| 4 | L155→L158 (Sai) | U102-WB-05, U102-WB-03, U102-WB-01 |
| 5 | L158→L159 (Đúng) | U102-WB-05 |
| 6 | L158→L161 (Sai) | U102-WB-03, U102-WB-01 |
| 7 | L165→L166 (lặp) | U102-WB-03, U102-WB-01 |
| 8 | L165→L172 (thoát vòng lặp) | U102-WB-01 |
| 9 | L166→L165 (Sai) | U102-WB-03, U102-WB-01 |
| 10 | L166→L167 (Đúng) | U102-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U102-WB-01 | is_html_export=False; accept_header='application/octet-stream' | assert result == "html-response"; assert calls == [("html", {"page": "1"})] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) | Pass |
| U102-WB-02 | is_html_export=False; accept_header='text/html' | assert result == "html-response"; assert calls == [("html", {"page": "1"})] | L151→L155 (Sai); L155→L156 (Đúng) | Pass |
| U102-WB-03 | accept_header='application/json' | expected_url='https://example.com/schedule.json' ¦ assert response.status_code == 303; assert response["Location"] == expected_url; assert calls == [] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) | Pass |
| U102-WB-04 | accept_header=' */* ' | assert result == "text-response"; assert calls == [("text", {"version": "v1"})] | L151→L152 (Đúng) | Pass |
| U102-WB-05 | accept_header='text/plain' | assert result == "text-response"; assert calls == [("text", {"version": "v1"})] | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U102-WB-01: `Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-application/octet-stream]`
- U102-WB-02: `Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-text/html]`
- U102-WB-03: `Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_redirects_for_export_accept_headers[application/json-https://example.com/schedule.json]`
- U102-WB-04: `Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[ */* ]`
- U102-WB-05: `Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[text/plain]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
