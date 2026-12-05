# U024 · `check_access_permissions`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/validators/organiser.py`](../../../../src/pretalx/event/validators/organiser.py) dòng 9–74 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 16 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 22 − 16 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 4 |
| File test | [`test_event_validators_organiser_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_validators_organiser_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 9  def check_access_permissions(organiser, exclude_team=None):
10      """Validate that an organiser still has the required team coverage.
11  
12      Run inside a transaction after any team or permission change. Raises if
13      coverage is broken, returns a list of ``(code, message)`` warnings for
14      softer issues that should be surfaced but not block the change.
15  
16      Pass ``exclude_team`` to dry-run the deletion of that team.
17      """
18      warnings = []
19      qs = (
20          organiser.teams.all()
21          .annotate(member_count=Count("members"))
22          .filter(member_count__gt=0)
23          .prefetch_related("limit_events")
24      )
25      if exclude_team is not None:
26          qs = qs.exclude(pk=exclude_team.pk)
27      teams = list(qs)  # Prevent knock-on queries
28      if not [t for t in teams if t.can_change_teams]:
29          raise ValidationError(
30              _(
31                  "There must be at least one team with the permission to change teams, as otherwise nobody can create new teams or grant permissions to existing teams."
32              )
33          )
34      if not [t for t in teams if t.can_create_events]:
35          warnings.append(
36              (
37                  "no_can_create_events",
38                  _("Nobody on your teams has the permission to create new events."),
39              )
40          )
41      if not [t for t in teams if t.can_change_organiser_settings]:
42          warnings.append(
43              (
44                  "no_can_change_organiser_settings",
45                  _(
46                      "Nobody on your teams has the permission to change organiser-level settings."
47                  ),
48              )
49          )
50  
51      for event in organiser.events.all():
52          event_teams = [
53              t for t in teams if t.all_events or event in t.limit_events.all()
54          ]
55          if not event_teams:
56              raise ValidationError(
57                  str(
58                      _(
59                          "There must be at least one team with access to every event. Currently, nobody has access to {event_name}."
60                      )
61                  ).format(event_name=event.name)
62              )
63          if not [t for t in event_teams if t.can_change_event_settings]:
64              warnings.append(
65                  (
66                      "no_can_change_event_settings",
67                      str(
68                          _(
69                              "Nobody on your teams has the permissions to change settings for the event {event_name}"
70                          )
71                      ).format(event_name=event.name),
72                  )
73              )
74      return warnings
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L18–25: if exclude_team is not None"}
  B2["L26: qs = qs.exclude(pk=exclude_team.pk)"]
  B3{"L27–28: if not [t for t in teams if t.can_change_teams]"}
  B4["L29: raise ValidationError("]
  B5{"L34: if not [t for t in teams if t.can_create_events]"}
  B6["L35: warnings.append("]
  B7{"L41: if not [t for t in teams if t.can_change_organiser_settings]"}
  B8["L42: warnings.append("]
  B9{"L51: for event in organiser.events.all()"}
  B10{"L52–55: if not event_teams"}
  B11["L56: raise ValidationError("]
  B12{"L63: if not [t for t in event_teams if t.can_change_event_settin…"}
  B13["L64: warnings.append("]
  B14["L74: return warnings"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B14
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 -- Sai --> B9
  B12 -- Đúng --> B13
  B13 --> B9
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L25→L26 (Đúng) | U024-WB-03 |
| 2 | L25→L27 (Sai) | U024-WB-04, U024-WB-01, U024-WB-02 |
| 3 | L28→L29 (Đúng) | U024-WB-03 |
| 4 | L28→L34 (Sai) | U024-WB-04, U024-WB-01, U024-WB-02 |
| 5 | L34→L35 (Đúng) | U024-WB-04, U024-WB-01 |
| 6 | L34→L41 (Sai) | U024-WB-02 |
| 7 | L41→L42 (Đúng) | U024-WB-04, U024-WB-01 |
| 8 | L41→L51 (Sai) | U024-WB-02 |
| 9 | L51→L52 (lặp) | U024-WB-04, U024-WB-01, U024-WB-02 |
| 10 | L51→L74 (thoát vòng lặp) | U024-WB-01, U024-WB-02 |
| 11 | L55→L56 (Đúng) | U024-WB-04 |
| 12 | L55→L63 (Sai) | U024-WB-01, U024-WB-02 |
| 13 | L63→L51 (Sai) | U024-WB-02 |
| 14 | L63→L64 (Đúng) | U024-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U024-WB-01 | Kịch bản dựng trong test: collects soft warnings | assert codes == [ "no_can_create_events", "no_can_change_organiser_settings", "no_can_change_event_settings", ] | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) | Pass |
| U024-WB-02 | Kịch bản dựng trong test: returns empty warnings when fully covered | assert check_access_permissions(organiser) == [] | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) | Pass |
| U024-WB-03 | Kịch bản dựng trong test: raises when no team can change teams | ném ValidationError | L25→L26 (Đúng); L28→L29 (Đúng) | Pass |
| U024-WB-04 | Kịch bản dựng trong test: raises when event has no covering team | assert "Conf" in str(exc_info.value); ném ValidationError | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U024-WB-01: `Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_collects_soft_warnings`
- U024-WB-02: `Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_returns_empty_warnings_when_fully_covered`
- U024-WB-03: `Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_raises_when_no_team_can_change_teams`
- U024-WB-04: `Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_raises_when_event_has_no_covering_team`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
