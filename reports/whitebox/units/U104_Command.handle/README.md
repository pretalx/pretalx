# U104 · `Command.handle`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/management/commands/init.py`](../../../../src/pretalx/common/management/commands/init.py) dòng 56–128 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 16 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 20 − 16 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_common_cmd_init_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_cmd_init_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 55      @transaction.atomic
 56      def handle(self, *args, **options):
 57          self.stdout.write(
 58              self.style.SUCCESS(
 59                  "\nWelcome to pretalx! This is my initialization command, please use it only once."
 60              )
 61          )
 62  
 63          if options["interactive"]:
 64              self.stdout.write(
 65                  "You can abort this command at any time using C-c, and it will save no data."
 66              )
 67          else:
 68              required_env_vars = (
 69                  "DJANGO_SUPERUSER_EMAIL",
 70                  "DJANGO_SUPERUSER_EMAIL",
 71                  organiser_name_env,
 72                  organiser_slug_env,
 73              )
 74              for env_var in required_env_vars:
 75                  if not environ.get(env_var):
 76                      self.stdout.write(
 77                          self.style.ERROR(
 78                              f"You must provide the environment variable {env_var} "
 79                              "if you run this command in non-interactive mode.\n"
 80                              "Please refer to the documentation: https://docs.pretalx.org/administrator/commands/#init"
 81                          )
 82                      )
 83                      sys.exit(-1)
 84  
 85          self.stdout.write(
 86              "\nLet's get you a user with the right to create new events and access every event on this pretalx instance."
 87          )
 88          call_command("createsuperuser", interactive=options["interactive"])
 89  
 90          user = User.objects.order_by("-id").filter(is_administrator=True).first()
 91  
 92          self.stdout.write(
 93              "\nLet's also create a first organiser: This will allow you to invite further people and create events."
 94          )
 95          self.stdout.write("\n")
 96  
 97          organiser_name = self.get_nonempty(
 98              f'Name (e.g. "{organiser_name_default}"): ',
 99              organiser_name_env if not options["interactive"] else None,
100          )
101          while True:
102              organiser_slug = self.get_nonempty(
103                  f'Slug (e.g. "{organiser_slug_default}", used in urls): ',
104                  organiser_slug_env if not options["interactive"] else None,
105              )
106              try:
107                  organiser, team = create_organiser_with_team(
108                      name=organiser_name, slug=organiser_slug, users=[user]
109                  )
110              except ValidationError as error:
111                  for message in error.messages:
112                      self.stdout.write(self.style.ERROR(f"  {message}"))
113                  if not options["interactive"]:
114                      sys.exit(-1)
115                  continue
116              break
117  
118          event_url = urljoin(settings.SITE_URL, reverse("orga:event.create"))
119          team_url = urljoin(
120              settings.SITE_URL,
121              reverse(
122                  "orga:organiser.teams.update",
123                  kwargs={"organiser": organiser.slug, "pk": team.pk},
124              ),
125          )
126          self.stdout.write(self.style.SUCCESS("\nNow that this is done, you can:"))
127          self.stdout.write(f" - Create your first event at {event_url}")
128          self.stdout.write(f" - Invite somebody to the organiser team at {team_url}")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L57–63: if options['interactive']"}
  B2["L64: self.stdout.write("]
  B3["L68: required_env_vars = ("]
  B4{"L74: for env_var in required_env_vars"}
  B5{"L75: if not environ.get(env_var)"}
  B6["L76–83: self.stdout.write( … sys.exit(-1)"]
  B7["L85–97: self.stdout.write( … organiser_name = self.get_non…"]
  B8["L101–128: while True: … self.stdout.write(f#quot; - I…"]
  B9["L110: except ValidationError as error:"]
  B10{"L111: for message in error.messages"}
  B11["L112: self.stdout.write(self.style.ERROR(f#quot; {message}#quot;))"]
  B12{"L113: if not options['interactive']"}
  B13["L114: sys.exit(-1)"]
  B14["L115: continue"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B7
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B7
  B5 -- Sai --> B4
  B5 -- Đúng --> B6
  B6 --> B4
  B7 --> B8
  B8 --> EXIT
  B9 --> B10
  B10 -- lặp --> B11
  B10 -- thoát vòng lặp --> B12
  B11 --> B10
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> B8
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L63→L64 (Đúng) | U104-WB-02 |
| 2 | L63→L68 (Sai) | U104-WB-01, U104-WB-03 |
| 3 | L74→L75 (lặp) | U104-WB-01, U104-WB-03 |
| 4 | L74→L85 (thoát vòng lặp) | U104-WB-01 |
| 5 | L75→L74 (Sai) | U104-WB-01 |
| 6 | L75→L76 (Đúng) | U104-WB-03 |
| 7 | L111→L112 (lặp) | U104-WB-02, U104-WB-01 |
| 8 | L111→L113 (thoát vòng lặp) | U104-WB-02, U104-WB-01 |
| 9 | L113→L114 (Đúng) | U104-WB-01 |
| 10 | L113→L115 (Sai) | U104-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U104-WB-01 | Kịch bản dựng trong test: non interactive validation error exits | assert exc.value.code == -1; assert "[ERROR] Bad slug" in cmd.stdout.getvalue(); ném SystemExit | L63→L68 (Sai); L74→L75 (lặp); L74→L85 (thoát vòng lặp); L75→L74 (Sai); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L114 (Đúng) | Pass |
| U104-WB-02 | Kịch bản dựng trong test: interactive retries validation error and succeeds | assert calls == [("createsuperuser", True)]; assert "abort this command at any time" in output; assert "[ERROR] Invalid slug" in output; … (+2 assert) | L63→L64 (Đúng); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L115 (Sai) | Pass |
| U104-WB-03 | Kịch bản dựng trong test: non interactive missing env var exits | assert exc.value.code == -1; assert "DJANGO_SUPERUSER_EMAIL" in cmd.stdout.getvalue(); ném SystemExit | L63→L68 (Sai); L74→L75 (lặp); L75→L76 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U104-WB-01: `Unit/whitebox/test_common_cmd_init_units.py::test_handle_non_interactive_validation_error_exits`
- U104-WB-02: `Unit/whitebox/test_common_cmd_init_units.py::test_handle_interactive_retries_validation_error_and_succeeds`
- U104-WB-03: `Unit/whitebox/test_common_cmd_init_units.py::test_handle_non_interactive_missing_env_var_exits`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
