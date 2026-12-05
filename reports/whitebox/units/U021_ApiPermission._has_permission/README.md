# U021 · `ApiPermission._has_permission`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/permissions.py`](../../../../src/pretalx/api/permissions.py) dòng 29–85 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 19 nút, E = 28 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 28 − 19 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 8 |
| File test | [`test_U021_ApiPermission__has_permission.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
29      def _has_permission(self, view, obj, request):
30          """
31          We check multiple levels of permissions:
32          - Is the auth token active in the first place (not expired)
33          - Does the auth token have access to the event
34          - Does the auth token have access to the endpoint (with the method used)
35          - Does the user have the required additional object-level permissions
36          """
37          event = getattr(request, "event", None)
38          if token := request.auth:
39              if event:
40                  if not token.all_events and event not in token.limit_events.all():
41                      return False
42                  # Reviewers can only access the API if they are allowed to see
43                  # speaker names in this phase / by their team settings — otherwise
44                  # we can’t guarantee that ?expand= lookups won’t leak
45                  # non-anonymised information.
46                  if is_only_reviewer(request.user, event) and not can_view_speaker_names(
47                      request.user, event
48                  ):
49                      return False
50              elif (
51                  organiser := getattr(request, "organiser", None)
52              ) and not token.all_events:
53                  # Organiser-level endpoints can only be reached if the token
54                  # covers all existing events, either implicitly via all_events
55                  # or explicitly by listing them all.
56                  # If an organiser has no events yet, only tokens valid for
57                  # all_events can be used for organiser-level endpoints.
58                  coverage = organiser.events.aggregate(
59                      total=Count("pk"),
60                      uncovered=Count("pk", filter=~Q(pk__in=token.limit_events.all())),
61                  )
62                  if not coverage["total"] or coverage["uncovered"]:
63                      return False
64              endpoint = getattr(view, "endpoint", None)
65              if endpoint:
66                  permission_action = "retrieve" if view.action == "log" else view.action
67                  if not token.has_endpoint_permission(endpoint, permission_action):
68                      return False
69  
70          if view.detail and not obj:
71              # Early out as DRF will check permissions on detail endpoints twice,
72              # once without an object passed and once with.
73              return True
74  
75          permission_object = self.get_permission_object(
76              view, obj, request, detail=view.detail
77          )
78          permission_map = getattr(view, "permission_map", None) or {}
79          # The log endpoint should behave like the retrieve endpoint
80          permission_action = "retrieve" if view.action == "log" else view.action
81          permission_required = permission_map.get(permission_action)
82          if not permission_required:
83              model_action = MODEL_PERMISSION_MAP.get(permission_action, view.action)
84              permission_required = view.queryset.model.get_perm(model_action)
85          return request.user.has_perm(permission_required, permission_object)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L37–38: if (token := request.auth)"}
  B2{"L39: if event"}
  B3{"L40: if not token.all_events and event not in token.limit_events…"}
  B4["L41: return False"]
  B5{"L46: if is_only_reviewer(request.user, event) and (not can_view_…"}
  B6["L49: return False"]
  B7{"L50: if (organiser := getattr(request, 'organiser', None)) and (…"}
  B8{"L58–62: if not coverage['total'] or coverage['uncovered']"}
  B9["L63: return False"]
  B10{"L64–65: if endpoint"}
  B11{"L66–67: if not token.has_endpoint_permission(endpoint, permission_a…"}
  B12["L68: return False"]
  B13{"L70: if view.detail and (not obj)"}
  B14["L73: return True"]
  B15{"L75–82: if not permission_required"}
  B16["L83–84: model_action = MODEL_PERMISSI… … permission_required = view.qu…"]
  B17["L85: return request.user.has_perm(permission_required, permissio…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B13
  B2 -- Đúng --> B3
  B2 -- Sai --> B7
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B10
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B10
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B13
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> EXIT
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> EXIT
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L38→L39 (Đúng) | U021-WB-02, U021-WB-07, U021-WB-05, U021-WB-03, U021-WB-08, U021-WB-06, U021-WB-01 |
| 2 | L38→L70 (Sai) | U021-WB-04 |
| 3 | L39→L40 (Đúng) | U021-WB-07, U021-WB-05, U021-WB-06, U021-WB-01 |
| 4 | L39→L50 (Sai) | U021-WB-02, U021-WB-03, U021-WB-08 |
| 5 | L40→L41 (Đúng) | U021-WB-06 |
| 6 | L40→L46 (Sai) | U021-WB-07, U021-WB-05, U021-WB-01 |
| 7 | L46→L49 (Đúng) | U021-WB-07 |
| 8 | L46→L64 (Sai) | U021-WB-05, U021-WB-01 |
| 9 | L50→L58 (Đúng) | U021-WB-03, U021-WB-08 |
| 10 | L50→L64 (Sai) | U021-WB-02 |
| 11 | L62→L63 (Đúng) | U021-WB-03 |
| 12 | L62→L64 (Sai) | U021-WB-08 |
| 13 | L65→L66 (Đúng) | U021-WB-02, U021-WB-05 |
| 14 | L65→L70 (Sai) | U021-WB-08, U021-WB-01 |
| 15 | L67→L68 (Đúng) | U021-WB-05 |
| 16 | L67→L70 (Sai) | U021-WB-02 |
| 17 | L70→L73 (Đúng) | U021-WB-02 |
| 18 | L70→L75 (Sai) | U021-WB-08, U021-WB-01, U021-WB-04 |
| 19 | L82→L83 (Đúng) | U021-WB-04 |
| 20 | L82→L85 (Sai) | U021-WB-08, U021-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U021-WB-01 | only_reviewer=False; can_view_names=False | expected=True ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) | Pass |
| U021-WB-02 | Kịch bản dựng trong test: token without event or organiser skips scope checks | assert api_permissions.ApiPermission()._has_permission(view, None, request) is True | L38→L39 (Đúng); L39→L50 (Sai); L50→L64 (Sai); L65→L66 (Đúng); L67→L70 (Sai); L70→L73 (Đúng) | Pass |
| U021-WB-03 | coverage={'total': 0, 'uncovered': 0} | expected=False ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L63 (Đúng) | Pass |
| U021-WB-04 | Kịch bản dựng trong test: without permission map uses model perm | assert api_permissions.ApiPermission()._has_permission(view, obj, request) is False; assert perm_calls == [("model:view", obj)] | L38→L70 (Sai); L70→L75 (Sai); L82→L83 (Đúng) | Pass |
| U021-WB-05 | Kịch bản dựng trong test: token endpoint denied returns false | assert api_permissions.ApiPermission()._has_permission(view, None, request) is False | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L66 (Đúng); L67→L68 (Đúng) | Pass |
| U021-WB-06 | Kịch bản dựng trong test: token event not in limit events returns false | assert api_permissions.ApiPermission()._has_permission(view, None, request) is False | L38→L39 (Đúng); L39→L40 (Đúng); L40→L41 (Đúng) | Pass |
| U021-WB-07 | only_reviewer=True; can_view_names=False | expected=False ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L49 (Đúng) | Pass |
| U021-WB-08 | coverage={'total': 2, 'uncovered': 0} | expected=True ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) | Pass |

Test tương ứng (pytest node id):

- U021-WB-01: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_reviewer_anonymisation_check[False-False-True]`
- U021-WB-02: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_without_event_or_organiser_skips_scope_checks`
- U021-WB-03: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_organiser_event_coverage[coverage0-False]`
- U021-WB-04: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_without_permission_map_uses_model_perm`
- U021-WB-05: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_endpoint_denied_returns_false`
- U021-WB-06: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_not_in_limit_events_returns_false`
- U021-WB-07: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_reviewer_anonymisation_check[True-False-False]`
- U021-WB-08: `Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_organiser_event_coverage[coverage2-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
