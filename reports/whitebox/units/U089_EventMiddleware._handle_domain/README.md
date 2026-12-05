# U089 · `EventMiddleware._handle_domain`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/event.py`](../../../../src/pretalx/common/middleware/event.py) dòng 186–228 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 1 |
| File test | [`test_U089_EventMiddleware__handle_domain.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U089_EventMiddleware__handle_domain.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
186      def _handle_domain(self, request, url, host):
187          if url.url_name in ANY_DOMAIN_ALLOWED or request.path.startswith("/api/"):
188              return None
189  
190          default_domain, default_port = split_domain_port(settings.SITE_NETLOC)
191          on_default_domain = (
192              request.host == default_domain and request.port == default_port
193          )
194          # Debug and local hosts count as default domains
195          request.uses_custom_domain = (
196              not on_default_domain
197              and not settings.DEBUG
198              and request.host not in LOCAL_HOST_NAMES
199          )
200  
201          if request.event:
202              return self._handle_event_domain(request)
203  
204          if not request.uses_custom_domain:
205              # Non-event requests on default domains or debug/local domains are fine
206              return None
207  
208          if request.path.startswith("/orga"):
209              # Non-event orga pages belong on the main domain.
210              return redirect(urljoin(settings.SITE_URL, request.get_full_path()))
211  
212          if events := events_for_custom_domain(
213              request.scheme, host, domain=request.host
214          ):
215              # Non-event page on custom domain is redirected to most recent event if possible
216              request.custom_domain_events = events
217              public_event = events.filter(is_public=True).first()
218              if public_event:
219                  return redirect(public_event.urls.base.full())
220              # Events exist, but no public ones. We accept leaking the domain (which
221              # we do anyways by serving a cert) and show the start page instead of
222              # confusing organisers with a 404.
223              return None
224  
225          # No event given, and we do not know the host requested. This should never happen,
226          # as the web server should not have forwarded this request (and provided a cert
227          # for it) without knowing it lives here; but caching and races can still happen.
228          raise DisallowedHost(f"Unknown host: {host}")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L187: if url.url_name in ANY_DOMAIN_ALLOWED or request.path.start…"}
  B2["L188: return None"]
  B3{"L190–201: if request.event"}
  B4["L202: return self._handle_event_domain(request)"]
  B5{"L204: if not request.uses_custom_domain"}
  B6["L206: return None"]
  B7{"L208: if request.path.startswith('/orga')"}
  B8["L210: return redirect(urljoin(settings.SITE_URL, request.get_full…"]
  B9{"L212: if (events := events_for_custom_domain(request.scheme, host…"}
  B10{"L216–218: if public_event"}
  B11["L219: return redirect(public_event.urls.base.full())"]
  B12["L223: return None"]
  B13["L228: raise DisallowedHost(f#quot;Unknown host: {host}#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B13
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L187→L188 (Đúng) | U089-WB-01 |
| 2 | L187→L190 (Sai) | U089-WB-01 |
| 3 | L201→L202 (Đúng) | U089-WB-01 |
| 4 | L201→L204 (Sai) | U089-WB-01 |
| 5 | L204→L206 (Đúng) | U089-WB-01 |
| 6 | L204→L208 (Sai) | U089-WB-01 |
| 7 | L208→L210 (Đúng) | U089-WB-01 |
| 8 | L208→L212 (Sai) | U089-WB-01 |
| 9 | L212→L216 (Đúng) | U089-WB-01 |
| 10 | L212→L228 (Sai) | U089-WB-01 |
| 11 | L218→L219 (Đúng) | U089-WB-01 |
| 12 | L218→L223 (Sai) | U089-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U089-WB-01 | Kịch bản dựng trong test: branches | assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "custom.example.com") is None ); assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com") == "event-domain-result" ); assert ( mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com… | L187→L188 (Đúng); L187→L190 (Sai); L201→L202 (Đúng); L201→L204 (Sai); L204→L206 (Đúng); L204→L208 (Sai); L208→L210 (Đúng); L208→L212 (Sai); L212→L216 (Đúng); L212→L228 (Sai); L218→L219 (Đúng); L218→L223 (Sai) | Pass |

Test tương ứng (pytest node id):

- U089-WB-01: `Unit/bo_test_c2/test_U089_EventMiddleware__handle_domain.py::test_handle_domain_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
