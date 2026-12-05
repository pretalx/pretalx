# U075 · `log_initial`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/text/console.py`](../../../../src/pretalx/common/text/console.py) dòng 91–136 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 11 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (đồ thị có P = 1 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_common_text_console_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_text_console_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 91  def log_initial():
 92      with suppress(Exception):  # geteuid is not available on all OS
 93          if os.geteuid() == 0:
 94              print_line("You are running pretalx as root, why?", bold=True)
 95  
 96      if not getattr(settings, "CONFIG_FILES", None):
 97          # We are running with weird/test settings, skip output
 98          return
 99  
100      db_settings = settings.DATABASES.get("default") or {}
101      db_backend = db_settings.get("ENGINE", "").rsplit(".")[-1]
102      # Lines is a list of (text, bold)
103      lines = [
104          (f"pretalx v{__version__}", True),
105          (f"Settings:  {', '.join(str(path) for path in settings.CONFIG_FILES)}", False),
106          (f"Database:  {db_settings.get('NAME')} ({db_backend})", False),
107          (f"Logging:   {settings.LOG_DIR}", False),
108          (f"Python:    {executable}", False),
109          (f"Source:    {Path(__file__).parent.parent.parent}", False),
110      ]
111      if settings.PLUGINS:
112          plugin_lines = textwrap.wrap(", ".join(settings.PLUGINS), width=92)
113          lines.append((f"Plugins:   {plugin_lines[0]}", False))
114          lines += [(" " * 11 + line, False) for line in plugin_lines[1:]]
115      if settings.DEBUG:
116          lines += [("DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!", True)]
117      image = """
118  ┏━━━━━━━━━━┓
119  ┃  ┌─·──╮  ┃
120  ┃  │  O │  ┃
121  ┃  │ ┌──╯  ┃
122  ┃  └─┘     ┃
123  ┗━━━┯━┯━━━━┛
124      ╰─╯
125      """.strip().split("\n")
126      img_width = len(image[0])
127      image[-1] += " " * (img_width - len(image[-1]))
128      image += [" " * img_width for _ in repeat(None, (len(lines) - len(image)))]
129  
130      lines = [(f"{image[no]}  {line[0]}", line[1]) for no, line in enumerate(lines)]
131  
132      size = max(len(line[0]) for line in lines) + 4
133      start_box(size)
134      for line in lines:
135          print_line(line[0], box=True, bold=line[1], size=size)
136      end_box(size)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L92–93: if os.geteuid() == 0"}
  B2["L94: print_line(#quot;You are running pretalx as root, why?#quot;, bold=Tr…"]
  B3{"L96: if not getattr(settings, 'CONFIG_FILES', None)"}
  B4["L98: return"]
  B5["L100–114: db_settings = settings.DATABA… … lines += [(#quot; #quot; * 11…"]
  B6["L117–133: image = #quot;#quot;#quot; … start_box(size)"]
  B7{"L134: for line in lines"}
  B8["L135: print_line(line[0], box=True, bold=line[1], size=size)"]
  B9["L136: end_box(size)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B6 --> B7
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> B9
  B8 --> B7
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L93→L94 (Đúng) | U075-WB-02 |
| 2 | L93→L96 (Sai) | U075-WB-01 |
| 3 | L96→L100 (Sai) | U075-WB-01 |
| 4 | L96→L98 (Đúng) | U075-WB-02 |
| 5 | L134→L135 (lặp) | U075-WB-01 |
| 6 | L134→L136 (thoát vòng lặp) | U075-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U075-WB-01 | Kịch bản dựng trong test: with plugins and debug and non root | assert calls[0][0] == "start"; assert calls[-1][0] == "end"; assert any("pretalx v" in text for text in line_texts); … (+3 assert) | L93→L96 (Sai); L96→L100 (Sai); L134→L135 (lặp); L134→L136 (thoát vòng lặp) | Pass |
| U075-WB-02 | Kịch bản dựng trong test: skips when config files missing | assert calls == [("line", "You are running pretalx as root, why?", False, True, None)] | L93→L94 (Đúng); L96→L98 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U075-WB-01: `Unit/whitebox/test_common_text_console_units.py::test_log_initial_with_plugins_and_debug_and_non_root`
- U075-WB-02: `Unit/whitebox/test_common_text_console_units.py::test_log_initial_skips_when_config_files_missing`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
