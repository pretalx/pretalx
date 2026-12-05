# U035 · `orga_events`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/context_processors.py`](../../../../src/pretalx/orga/context_processors.py) dòng 23–82 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 16 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 21 − 16 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 6 |
| File test | [`test_orga_context_processors_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_context_processors_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
23  def orga_events(request):
24      """Add data to all template contexts."""
25      context = {"settings": settings}
26  
27      if not request.path.startswith("/orga/"):
28          return {}
29  
30      if not getattr(request, "user", None) or not request.user.is_authenticated:
31          return context
32  
33      if not getattr(request, "event", None):
34          context["nav_global"] = [
35              entry
36              for entry in collect_signal(
37                  nav_global, {"sender": None, "request": request}
38              )
39              if entry
40          ]
41          return context
42  
43      _nav_event = []
44      for _, response in nav_event.send_robust(request.event, request=request):
45          _nav_event += response if (response and isinstance(response, list)) else []
46  
47      context["nav_event"] = _nav_event
48      context["nav_settings"] = collect_signal(
49          nav_event_settings, {"sender": request.event, "request": request}
50      )
51      context["nav_settings_expanded"] = any(
52          request.path == setting["url"] for setting in context["nav_settings"]
53      )
54      context["html_head"] = join_html_responses(
55          html_head.send_robust(request.event, request=request)
56      )
57  
58      # A session on the custom domain is needed for privileged views (seeing
59      # anything before the event is public, seeing the WIP schedule).
60      if request.event.custom_domain and (
61          (
62              not request.event.is_public
63              and request.user.has_perm("event.view_event", request.event)
64          )
65          or request.user.has_perm("schedule.orga_view_schedule", request.event)
66      ):
67          child_session_key = f"child_session_{request.event.pk}"
68          child_session = request.session.get(child_session_key)
69          store = SessionStore()
70          if not child_session or not store.exists(child_session):
71              store[f"pretalx_event_access_{request.event.pk}"] = (
72                  request.session.session_key
73              )
74              store.create()
75              context["new_session"] = store.session_key
76              request.session[child_session_key] = store.session_key
77          else:
78              context["new_session"] = child_session
79  
80      context["pagination_sizes"] = [50, 100, 250]
81  
82      return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L25–27: if not request.path.startswith('/orga/')"}
  B2["L28: return {}"]
  B3{"L30: if not getattr(request, 'user', None) or not request.user.i…"}
  B4["L31: return context"]
  B5{"L33: if not getattr(request, 'event', None)"}
  B6["L34–41: context[#quot;nav_global#quot… … return context"]
  B7["L43: _nav_event = []"]
  B8{"L44: for (_, response) in nav_event.send_robust(request.event, r…"}
  B9["L45: _nav_event += response if (response and isinstance(response…"]
  B10{"L47–60: if request.event.custom_domain and (not request.event.is_pu…"}
  B11{"L67–70: if not child_session or not store.exists(child_session)"}
  B12["L71–76: store[f#quot;pretalx_event_ac… … request.session[child_session…"]
  B13["L78: context[#quot;new_session#quot;] = child_session"]
  B14["L80–82: context[#quot;pagination_size… … return context"]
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
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B10
  B9 --> B8
  B10 -- Đúng --> B11
  B10 -- Sai --> B14
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B14
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L27→L28 (Đúng) | U035-WB-04 |
| 2 | L27→L30 (Sai) | U035-WB-03, U035-WB-01, U035-WB-05, U035-WB-06, U035-WB-02 |
| 3 | L30→L31 (Đúng) | U035-WB-05 |
| 4 | L30→L33 (Sai) | U035-WB-03, U035-WB-01, U035-WB-06, U035-WB-02 |
| 5 | L33→L34 (Đúng) | U035-WB-03 |
| 6 | L33→L43 (Sai) | U035-WB-01, U035-WB-06, U035-WB-02 |
| 7 | L44→L45 (lặp) | U035-WB-02 |
| 8 | L44→L47 (thoát vòng lặp) | U035-WB-01, U035-WB-06, U035-WB-02 |
| 9 | L60→L67 (Đúng) | U035-WB-01, U035-WB-06 |
| 10 | L60→L80 (Sai) | U035-WB-02 |
| 11 | L70→L71 (Đúng) | U035-WB-01 |
| 12 | L70→L78 (Sai) | U035-WB-06 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U035-WB-01 | Kịch bản dựng trong test: creates child session for private custom domain with perm | assert store.created is True; assert store["pretalx_event_access_7"] == "parent-123"; assert result["new_session"] == "child-999"; … (+1 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L71 (Đúng) | Pass |
| U035-WB-02 | Kịch bản dựng trong test: populates event nav and skips child session without custom domain | assert result["nav_event"] == [{"label": "Dashboard"}]; assert result["nav_settings"] == [{"url": "/orga/event/settings/"}]; assert result["nav_settings_expanded"] is True; … (+3 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L45 (lặp); L44→L47 (thoát vòng lặp); L60→L80 (Sai) | Pass |
| U035-WB-03 | Kịch bản dựng trong test: collects nav global without event | assert result["nav_global"] == [{"label": "Events"}]; assert "nav_event" not in result | L27→L30 (Sai); L30→L33 (Sai); L33→L34 (Đúng) | Pass |
| U035-WB-04 | Kịch bản dựng trong test: returns empty outside orga path | assert context_processors.orga_events(request) == {} | L27→L28 (Đúng) | Pass |
| U035-WB-05 | Kịch bản dựng trong test: returns settings only when unauthenticated | assert list(result.keys()) == ["settings"] | L27→L30 (Sai); L30→L31 (Đúng) | Pass |
| U035-WB-06 | Kịch bản dựng trong test: reuses existing child session when store has key | assert store.created is False; assert result["new_session"] == "existing-child" | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L78 (Sai) | Pass |

Test tương ứng (pytest node id):

- U035-WB-01: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_creates_child_session_for_private_custom_domain_with_perm`
- U035-WB-02: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_populates_event_nav_and_skips_child_session_without_custom_domain`
- U035-WB-03: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_collects_nav_global_without_event`
- U035-WB-04: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_returns_empty_outside_orga_path`
- U035-WB-05: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_returns_settings_only_when_unauthenticated`
- U035-WB-06: `Unit/whitebox/test_orga_context_processors_units.py::test_orga_events_reuses_existing_child_session_when_store_has_key`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
