# U017 · `render_diff`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/text/diff.py`](../../../../src/pretalx/common/text/diff.py) dòng 88–155 |
| Độ phức tạp Radon (CC) | 20 |
| CFG | N = 14 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (đồ thị có P = 1 thành phần rời: E − N + 2P = 5) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_common_text_diff_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_text_diff_units.py), [`test_common_tt_history_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_history_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 88  def render_diff(old_value, new_value, threshold=None, markdown=True):
 89      """
 90      Render a diff between old and new values.
 91  
 92      Returns:
 93          dict with:
 94          - is_diff: bool indicating if diff was applied
 95          - old: original old value (if not diff)
 96          - new: original new value (if not diff)
 97          - old_html: rendered HTML for old value (if diff)
 98          - new_html: rendered HTML for new value (if diff)
 99      """
100      old_str = str(old_value) if old_value is not None else ""
101      new_str = str(new_value) if new_value is not None else ""
102  
103      should_diff = (
104          isinstance(old_value, (str, type(None)))
105          and isinstance(new_value, (str, type(None)))
106          and old_value
107          and new_value
108          and (not threshold or (len(old_str) >= threshold or len(new_str) >= threshold))
109      )
110  
111      if not should_diff:
112          result = {"is_diff": False}
113          if not markdown:
114              return result
115          if detect_markdown(old_value):
116              result["old_html"] = mark_safe(render_markdown(old_value))  # noqa: S308  -- render_markdown sanitises
117          if detect_markdown(new_value):
118              result["new_html"] = mark_safe(render_markdown(new_value))  # noqa: S308  -- render_markdown sanitises
119          return result
120  
121      # Calculate word-level diff
122      dmp = diff_match_patch()
123      (old_chars, new_chars), token_array = _tokens_to_chars(old_str, new_str)
124      diffs = dmp.diff_main(old_chars, new_chars, False)
125      dmp.diff_cleanupSemantic(diffs)
126  
127      # Generate HTML for old and new versions
128      old_html_parts = []
129      new_html_parts = []
130      old_line_start = new_line_start = True
131      for op, chars in diffs:
132          text = "".join(token_array[ord(char)] for char in chars)
133          match op:
134              case diff_match_patch.DIFF_DELETE:
135                  old_html_parts.append(_render_change("del", text, old_line_start))
136                  old_line_start = text.endswith("\n")
137              case diff_match_patch.DIFF_INSERT:
138                  new_html_parts.append(_render_change("ins", text, new_line_start))
139                  new_line_start = text.endswith("\n")
140              case _:
141                  old_html_parts.append(escape(text))
142                  new_html_parts.append(escape(text))
143                  old_line_start = new_line_start = text.endswith("\n")
144  
145      old_html = "".join(old_html_parts)
146      new_html = "".join(new_html_parts)
147      if markdown and (detect_markdown(old_str) or detect_markdown(new_str)):
148          old_html = render_markdown(old_html)
149          new_html = render_markdown(new_html)
150  
151      return {
152          "is_diff": True,
153          "old_html": mark_safe(old_html),  # noqa: S308  -- built from escape() and render_markdown
154          "new_html": mark_safe(new_html),  # noqa: S308  -- built from escape() and render_markdown
155      }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L100–111: if not should_diff"}
  B2{"L112–113: if not markdown"}
  B3["L114: return result"]
  B4["L115–119: if detect_markdown(old_value): … return result"]
  B5["L122–130: dmp = diff_match_patch() … old_line_start = new_line_sta…"]
  B6{"L131: for (op, chars) in diffs"}
  B7{"L132–134: case diff_match_patch.DIFF_DELETE"}
  B8["L135–136: old_html_parts.append(_render… … old_line_start = text.endswit…"]
  B9{"L137: case diff_match_patch.DIFF_INSERT"}
  B10["L138–139: new_html_parts.append(_render… … new_line_start = text.endswit…"]
  B11["L140–143: case _: … old_line_start = new_line_sta…"]
  B12["L145–149: old_html = #quot;#quot;.join(… … new_html = render_markdown(ne…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B12
  B7 -- khớp --> B8
  B7 -- không khớp --> B9
  B8 --> B6
  B9 -- khớp --> B10
  B9 -- không khớp --> B11
  B10 --> B6
  B11 --> B6
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L111→L112 (Đúng) | U017-WB-03, U017-WB-01 |
| 2 | L111→L122 (Sai) | U017-WB-02, U017-WB-01 |
| 3 | L113→L114 (Đúng) | U017-WB-03 |
| 4 | L113→L115 (Sai) | U017-WB-01 |
| 5 | L131→L132 (lặp) | U017-WB-02, U017-WB-01 |
| 6 | L131→L145 (thoát vòng lặp) | U017-WB-02, U017-WB-01 |
| 7 | L134→L135 (khớp) | U017-WB-02, U017-WB-01 |
| 8 | L134→L137 (không khớp) | U017-WB-02, U017-WB-01 |
| 9 | L137→L138 (khớp) | U017-WB-02, U017-WB-01 |
| 10 | L137→L140 (không khớp) | U017-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U017-WB-01 | Kịch bản dựng trong test: change row localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) | Pass |
| U017-WB-02 | Kịch bản dựng trong test: markdown diff invokes render markdown | assert result["is_diff"] is True; assert result["old_html"].startswith("<rendered>"); assert "<del>old</del>" in result["old_html"]; … (+2 assert) | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) | Pass |
| U017-WB-03 | Kịch bản dựng trong test: non diff without markdown | assert result == {"is_diff": False} | L111→L112 (Đúng); L113→L114 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U017-WB-01: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_localized_dict_diffs`
- U017-WB-02: `Unit/whitebox/test_common_text_diff_units.py::test_render_diff_markdown_diff_invokes_render_markdown`
- U017-WB-03: `Unit/whitebox/test_common_text_diff_units.py::test_render_diff_non_diff_without_markdown`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
