# U046 · `Command.handle`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/management/commands/shell.py`](../../../../src/pretalx/common/management/commands/shell.py) dòng 59–141 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 25 nút, E = 32 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 11 (= E − N + 2 = 32 − 25 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 6 |
| File test | [`test_common_cmd_shell_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_cmd_shell_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 59      def handle(self, *args, **options):
 60          if self.is_non_interactive(options):
 61              options["verbosity"] = 0
 62  
 63          if options.pop("print_sql", None):
 64              connection.force_debug_cursor = True
 65              logger = logging.getLogger("django.db.backends")
 66              logger.setLevel(logging.DEBUG)
 67              # Further configuration for logger handler can be added here if needed
 68              # For example, to ensure output goes to stdout/stderr:
 69              if not logger.handlers:
 70                  handler = logging.StreamHandler()
 71                  logger.addHandler(handler)
 72  
 73          if options.pop("unsafe_disable_scopes", None):
 74              with scopes_disabled():
 75                  return super().handle(*args, **options)
 76  
 77          event_slug_str = options.pop("event", None)
 78          if not event_slug_str:
 79              self.stdout.write(
 80                  self.style.ERROR(
 81                      "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"
 82                  )
 83              )
 84              sys.exit(-1)
 85  
 86          event = Event.objects.filter(slug__iexact=event_slug_str.strip()).first()
 87          if not event:
 88              self.stdout.write(self.style.ERROR("Event not found!"))
 89              sys.exit(-1)
 90          self.scoped_event = event
 91  
 92          if (
 93              options["no_startup"]
 94              or os.environ.get("PYTHONSTARTUP")
 95              or self.is_non_interactive(options)
 96          ):
 97              # The user wants to skip startup execution or has their own startup file,
 98              # or we aren’t opening an interactive shell at all.
 99              with scope(event=event):
100                  return super().handle(*args, **options)
101  
102          # We’re setting the local event variable to the scoped event in a namedtempfile
103          # and are setting that to os.environ
104          runline = f"event = Event.objects.get(slug='{event.slug}')"
105          startup_file_name = None
106  
107          try:
108              with tempfile.NamedTemporaryFile(
109                  mode="w+", suffix=".py", delete=False
110              ) as f:
111                  startup_file_name = f.name
112                  f.write(runline)
113              os.environ["PYTHONSTARTUP"] = startup_file_name
114              use_ipython_style = False
115              interface = options.get("interface")
116              if interface not in ("bpython", "python"):
117                  with suppress(ImportError):
118                      import IPython  # noqa: F401, PLC0415 -- optional dependency
119  
120                      use_ipython_style = True
121  
122              if use_ipython_style:
123                  self.stdout.write(self.style.SUCCESS("In [0]: ") + "event")
124                  self.stdout.write(self.style.ERROR("Out[0]: ") + repr(event))
125              else:
126                  self.stdout.write(self.style.SUCCESS(">>> event"))
127                  self.stdout.write(self.style.SUCCESS(repr(event)))
128              self.stdout.write()
129  
130              with scope(event=event):
131                  return super().handle(*args, **options)
132          finally:
133              if (
134                  "PYTHONSTARTUP" in os.environ
135              ):  # pragma: no branch -- only untaken on tempfile creation failure
136                  del os.environ["PYTHONSTARTUP"]
137  
138              if startup_file_name:
139                  startup_file = Path(startup_file_name)
140                  if startup_file.exists():
141                      startup_file.unlink()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L60: if self.is_non_interactive(options)"}
  B2["L61: options[#quot;verbosity#quot;] = 0"]
  B3{"L63: if options.pop('print_sql', None)"}
  B4{"L64–69: if not logger.handlers"}
  B5["L70–71: handler = logging.StreamHandl… … logger.addHandler(handler)"]
  B6{"L73: if options.pop('unsafe_disable_scopes', None)"}
  B7["L74–75: with scopes_disabled(): … return super().handle(*args, …"]
  B8{"L77–78: if not event_slug_str"}
  B9["L79–84: self.stdout.write( … sys.exit(-1)"]
  B10{"L86–87: if not event"}
  B11["L88–89: self.stdout.write(self.style.… … sys.exit(-1)"]
  B12{"L90–92: if options['no_startup'] or os.environ.get('PYTHONSTARTUP')…"}
  B13["L99–100: with scope(event=event): … return super().handle(*args, …"]
  B14{"L104–116: if interface not in ('bpython', 'python')"}
  B15["L117: with suppress(ImportError):"]
  B16["L120: use_ipython_style = True"]
  B17{"L122: if use_ipython_style"}
  B18["L123–124: self.stdout.write(self.style.… … self.stdout.write(self.style.…"]
  B19["L126–127: self.stdout.write(self.style.… … self.stdout.write(self.style.…"]
  B20["L128–131: self.stdout.write() … return super().handle(*args, …"]
  B21{"L133: if 'PYTHONSTARTUP' in os.environ"}
  B22["L136: del os.environ[#quot;PYTHONSTARTUP#quot;]"]
  B23["L138–141: if startup_file_name: … startup_file.unlink()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> EXIT
  B14 -- Đúng --> B15
  B14 -- Sai --> B17
  B16 --> B17
  B17 -- Đúng --> B18
  B17 -- Sai --> B19
  B18 --> B20
  B19 --> B20
  B20 --> EXIT
  B21 --> B22
  B21 --> B23
  B22 --> B23
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L60→L61 (Đúng) | U046-WB-02 |
| 2 | L60→L63 (Sai) | U046-WB-01, U046-WB-05, U046-WB-03, U046-WB-04, U046-WB-06 |
| 3 | L63→L64 (Đúng) | U046-WB-02 |
| 4 | L63→L73 (Sai) | U046-WB-01, U046-WB-05, U046-WB-03, U046-WB-04, U046-WB-06 |
| 5 | L69→L70 (Đúng) | U046-WB-02 |
| 6 | L69→L73 (Sai) | U046-WB-02 |
| 7 | L73→L74 (Đúng) | U046-WB-02 |
| 8 | L73→L77 (Sai) | U046-WB-01, U046-WB-05, U046-WB-03, U046-WB-04, U046-WB-06 |
| 9 | L78→L79 (Đúng) | U046-WB-04 |
| 10 | L78→L86 (Sai) | U046-WB-01, U046-WB-05, U046-WB-03, U046-WB-06 |
| 11 | L87→L88 (Đúng) | U046-WB-06 |
| 12 | L87→L90 (Sai) | U046-WB-01, U046-WB-05, U046-WB-03 |
| 13 | L92→L104 (Sai) | U046-WB-01, U046-WB-03 |
| 14 | L92→L99 (Đúng) | U046-WB-05 |
| 15 | L116→L117 (Đúng) | U046-WB-01 |
| 16 | L116→L122 (Sai) | U046-WB-03 |
| 17 | L122→L123 (Đúng) | U046-WB-01 |
| 18 | L122→L126 (Sai) | U046-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U046-WB-01 | Kịch bản dựng trong test: interactive ipython style and cleanup | assert result == "ipython-ok"; assert "In [0]: event" in cmd._buffer.getvalue(); assert "PYTHONSTARTUP" not in shell_mod.os.environ; … (+2 assert) | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) | Pass |
| U046-WB-02 | Kịch bản dựng trong test: unsafe disable scopes and print sql | assert result == "super-ok"; assert super_calls == [{"verbosity": 0}]; assert shell_mod.connection.force_debug_cursor is True; … (+2 assert) | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) | Pass |
| U046-WB-03 | Kịch bản dựng trong test: interactive python interface and missing startup file | assert result == "python-ok"; assert ">>> event" in cmd._buffer.getvalue() | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) | Pass |
| U046-WB-04 | Kịch bản dựng trong test: missing event flag exits | assert exc.value.code == -1; assert "Call this command with an --event" in cmd._buffer.getvalue(); ném SystemExit | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) | Pass |
| U046-WB-05 | Kịch bản dựng trong test: skips startup when no startup is true | assert result == "no-startup-ok"; assert cmd.scoped_event is event; assert scoped == [{"event": event}] | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) | Pass |
| U046-WB-06 | Kịch bản dựng trong test: unknown event exits | assert exc.value.code == -1; assert "Event not found!" in cmd._buffer.getvalue(); ném SystemExit | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U046-WB-01: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_interactive_ipython_style_and_cleanup`
- U046-WB-02: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_unsafe_disable_scopes_and_print_sql`
- U046-WB-03: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_interactive_python_interface_and_missing_startup_file`
- U046-WB-04: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_missing_event_flag_exits`
- U046-WB-05: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_skips_startup_when_no_startup_is_true`
- U046-WB-06: `Unit/whitebox/test_common_cmd_shell_units.py::test_handle_unknown_event_exits`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
