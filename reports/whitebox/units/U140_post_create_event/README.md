# U140 · `post_create_event`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/domain/event.py`](../../../../src/pretalx/event/domain/event.py) dòng 54–84 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 15 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 21 − 15 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 2 |
| File test | [`test_event_domain_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_domain_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
53  @transaction.atomic
54  def post_create_event(event, *, user, deadline=None, display_settings=None):
55      if deadline is not None:
56          event.cfp.deadline = deadline.replace(tzinfo=event.tz)
57          event.cfp.save()
58  
59      if display_settings:
60          changed = False
61          for key, value in display_settings.items():
62              if value:
63                  event.display_settings[key] = value
64                  changed = True
65          if changed:
66              event.save(update_fields=["display_settings"])
67  
68      if event.logo:
69          event.process_image("logo")
70  
71      has_control_rights = user.teams.filter(
72          organiser=event.organiser,
73          all_events=True,
74          can_change_event_settings=True,
75          can_change_submissions=True,
76      ).exists()
77      if not has_control_rights:
78          team = event.organiser.teams.create(
79              name=_("Team {event.name}").format(event=event),
80              can_change_event_settings=True,
81              can_change_submissions=True,
82          )
83          team.members.add(user)
84          team.limit_events.add(event)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L55: if deadline is not None"}
  B2["L56–57: event.cfp.deadline = deadline… … event.cfp.save()"]
  B3{"L59: if display_settings"}
  B4["L60: changed = False"]
  B5{"L61: for (key, value) in display_settings.items()"}
  B6{"L62: if value"}
  B7["L63–64: event.display_settings[key] =… … changed = True"]
  B8{"L65: if changed"}
  B9["L66: event.save(update_fields=[#quot;display_settings#quot;])"]
  B10{"L68: if event.logo"}
  B11["L69: event.process_image(#quot;logo#quot;)"]
  B12{"L71–77: if not has_control_rights"}
  B13["L78–84: team = event.organiser.teams.… … team.limit_events.add(event)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B10
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B8
  B6 -- Sai --> B5
  B6 -- Đúng --> B7
  B7 --> B5
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L55→L56 (Đúng) | U140-WB-02 |
| 2 | L55→L59 (Sai) | U140-WB-01 |
| 3 | L59→L60 (Đúng) | U140-WB-02, U140-WB-01 |
| 4 | L59→L68 (Sai) | U140-WB-01 |
| 5 | L61→L62 (lặp) | U140-WB-02, U140-WB-01 |
| 6 | L61→L65 (thoát vòng lặp) | U140-WB-02, U140-WB-01 |
| 7 | L62→L61 (Sai) | U140-WB-02, U140-WB-01 |
| 8 | L62→L63 (Đúng) | U140-WB-02 |
| 9 | L65→L66 (Đúng) | U140-WB-02 |
| 10 | L65→L68 (Sai) | U140-WB-01 |
| 11 | L68→L69 (Đúng) | U140-WB-02 |
| 12 | L68→L71 (Sai) | U140-WB-01 |
| 13 | L77→L78 (Đúng) | U140-WB-02 |
| 14 | L77→thoát hàm (Sai) | U140-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U140-WB-01 | Kịch bản dựng trong test: skips optional branches and existing rights | assert saved_events == [] | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) | Pass |
| U140-WB-02 | Kịch bản dựng trong test: with all options and no control rights | assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc); assert len(cfp.saved) == 1; assert event.display_settings == {"schedule": "grid"}; … (+5 assert) | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U140-WB-01: `Unit/whitebox/test_event_domain_event_units.py::test_post_create_event_skips_optional_branches_and_existing_rights`
- U140-WB-02: `Unit/whitebox/test_event_domain_event_units.py::test_post_create_event_with_all_options_and_no_control_rights`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
