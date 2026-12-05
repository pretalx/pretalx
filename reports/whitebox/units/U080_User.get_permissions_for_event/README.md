# U080 · `User.get_permissions_for_event`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/models/user.py`](../../../../src/pretalx/person/models/user.py) dòng 334–371 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U080_User_get_permissions_for_event.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
334      def get_permissions_for_event(self, event) -> set:
335          """Returns a set of all permission a user has for the given event."""
336          cached = self.event_permission_cache.get(event.pk)
337          if cached and "permissions" in cached:
338              return cached["permissions"]
339          permissions = set()
340          if self.is_administrator:
341              permissions = {
342                  "can_create_events",
343                  "can_change_teams",
344                  "can_change_organiser_settings",
345                  "can_change_event_settings",
346                  "can_change_submissions",
347                  # No reviewer permissions; even admins should not be
348                  # able to review proposals without explicit perms.
349              }
350          teams = [
351              team
352              for team in self.cached_teams
353              if team.organiser_id == event.organiser_id
354              and (team.all_events or event.pk in team.limit_event_pks)
355          ]
356          reviewer_team_pks = set()
357          for team in teams:
358              permissions |= team.permission_set
359              if not team.is_reviewer or "__all__" in reviewer_team_pks:
360                  continue
361              if not team.limit_track_pks:
362                  # Blanket reviewer team: bypass any track restrictions.
363                  # Sentinel is resolved lazily in get_reviewer_tracks.
364                  reviewer_team_pks = {"__all__"}
365              else:
366                  reviewer_team_pks.add(team.pk)
367          self.event_permission_cache[event.pk] = {
368              "permissions": permissions,
369              "reviewer_team_pks": reviewer_team_pks,
370          }
371          return permissions
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L336–337: if cached and 'permissions' in cached"}
  B2["L338: return cached[#quot;permissions#quot;]"]
  B3{"L339–340: if self.is_administrator"}
  B4["L341: permissions = {"]
  B5["L350–356: teams = [ … reviewer_team_pks = set()"]
  B6{"L357: for team in teams"}
  B7{"L358–359: if not team.is_reviewer or '__all__' in reviewer_team_pks"}
  B8["L360: continue"]
  B9{"L361: if not team.limit_track_pks"}
  B10["L364: reviewer_team_pks = {#quot;__all__#quot;}"]
  B11["L366: reviewer_team_pks.add(team.pk)"]
  B12["L367–371: self.event_permission_cache[e… … return permissions"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B12
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B6
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B6
  B11 --> B6
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L337→L338 (Đúng) | U080-WB-04 |
| 2 | L337→L339 (Sai) | U080-WB-01, U080-WB-02, U080-WB-03 |
| 3 | L340→L341 (Đúng) | U080-WB-02 |
| 4 | L340→L350 (Sai) | U080-WB-01, U080-WB-03 |
| 5 | L357→L358 (lặp) | U080-WB-01, U080-WB-03 |
| 6 | L357→L367 (thoát vòng lặp) | U080-WB-01, U080-WB-02, U080-WB-03 |
| 7 | L359→L360 (Đúng) | U080-WB-01, U080-WB-03 |
| 8 | L359→L361 (Sai) | U080-WB-01, U080-WB-03 |
| 9 | L361→L364 (Đúng) | U080-WB-01 |
| 10 | L361→L366 (Sai) | U080-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U080-WB-01 | Kịch bản dựng trong test: blanket reviewer team short circuits track pks | assert perms == {"is_reviewer", "can_view_submissions"}; assert user.event_permission_cache[5]["reviewer_team_pks"] == {"__all__"} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) | Pass |
| U080-WB-02 | Kịch bản dựng trong test: administrator with no teams | assert perms == { "can_create_events", "can_change_teams", "can_change_organiser_settings", "can_change_event_settings", "can_change_submissions", }; assert user.event_permission_cache[2] == { "permissions": perms, "reviewer_team_pks": set(), } | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) | Pass |
| U080-WB-03 | Kịch bản dựng trong test: combines matching teams and track restrictions | assert perms == {"can_change_submissions", "is_reviewer"}; assert user.event_permission_cache[5]["reviewer_team_pks"] == {4} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) | Pass |
| U080-WB-04 | Kịch bản dựng trong test: returns cached permissions | assert user.get_permissions_for_event(event) == {"cached_perm"} | L337→L338 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U080-WB-01: `Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py::test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks`
- U080-WB-02: `Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py::test_get_permissions_for_event_administrator_with_no_teams`
- U080-WB-03: `Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py::test_get_permissions_for_event_combines_matching_teams_and_track_restrictions`
- U080-WB-04: `Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py::test_get_permissions_for_event_returns_cached_permissions`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
