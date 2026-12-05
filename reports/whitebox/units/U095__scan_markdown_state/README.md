# U095 · `_scan_markdown_state`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/preview.py`](../../../../src/pretalx/mail/domain/preview.py) dòng 27–41 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 16 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 23 − 16 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 3 |
| File test | [`test_U095_scan_markdown_state.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U095_scan_markdown_state.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
27  def _scan_markdown_state(text, state):
28      for index, char in enumerate(text):
29          if char == "\n":
30              state = _STATE_TEXT
31          elif state == _STATE_CODE:
32              if char == "`":
33                  state = _STATE_TEXT
34          elif state == _STATE_LINK_TARGET:
35              if char == ")":
36                  state = _STATE_TEXT
37          elif char == "`":
38              state = _STATE_CODE
39          elif char == "(" and index and text[index - 1] == "]":
40              state = _STATE_LINK_TARGET
41      return state
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L28: for (index, char) in enumerate(text)"}
  B2{"L29: if char == '\n'"}
  B3["L30: state = _STATE_TEXT"]
  B4{"L31: if state == _STATE_CODE"}
  B5{"L32: if char == '''"}
  B6["L33: state = _STATE_TEXT"]
  B7{"L34: if state == _STATE_LINK_TARGET"}
  B8{"L35: if char == ')'"}
  B9["L36: state = _STATE_TEXT"]
  B10{"L37: if char == '''"}
  B11["L38: state = _STATE_CODE"]
  B12{"L39: if char == '(' and index and (text[index - 1] == ']')"}
  B13["L40: state = _STATE_LINK_TARGET"]
  B14["L41: return state"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> B14
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B1
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Sai --> B1
  B5 -- Đúng --> B6
  B6 --> B1
  B7 -- Đúng --> B8
  B7 -- Sai --> B10
  B8 -- Sai --> B1
  B8 -- Đúng --> B9
  B9 --> B1
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B1
  B12 -- Sai --> B1
  B12 -- Đúng --> B13
  B13 --> B1
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L28→L29 (lặp) | U095-WB-02, U095-WB-03, U095-WB-01 |
| 2 | L28→L41 (thoát vòng lặp) | U095-WB-02, U095-WB-03, U095-WB-01 |
| 3 | L29→L30 (Đúng) | U095-WB-02 |
| 4 | L29→L31 (Sai) | U095-WB-02, U095-WB-03, U095-WB-01 |
| 5 | L31→L32 (Đúng) | U095-WB-02, U095-WB-03 |
| 6 | L31→L34 (Sai) | U095-WB-02, U095-WB-03, U095-WB-01 |
| 7 | L32→L28 (Sai) | U095-WB-02, U095-WB-03 |
| 8 | L32→L33 (Đúng) | U095-WB-03 |
| 9 | L34→L35 (Đúng) | U095-WB-01 |
| 10 | L34→L37 (Sai) | U095-WB-02, U095-WB-03, U095-WB-01 |
| 11 | L35→L28 (Sai) | U095-WB-01 |
| 12 | L35→L36 (Đúng) | U095-WB-01 |
| 13 | L37→L38 (Đúng) | U095-WB-02, U095-WB-03 |
| 14 | L37→L39 (Sai) | U095-WB-02, U095-WB-01 |
| 15 | L39→L28 (Sai) | U095-WB-02, U095-WB-01 |
| 16 | L39→L40 (Đúng) | U095-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U095-WB-01 | text='[label](https://example.com)'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L34 (Sai); L34→L35 (Đúng); L34→L37 (Sai); L35→L28 (Sai); L35→L36 (Đúng); L37→L39 (Sai); L39→L28 (Sai); L39→L40 (Đúng) | Pass |
| U095-WB-02 | text='`code\nnext line'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L30 (Đúng); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L34→L37 (Sai); L37→L38 (Đúng); L37→L39 (Sai); L39→L28 (Sai) | Pass |
| U095-WB-03 | text='`code`'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L32→L33 (Đúng); L34→L37 (Sai); L37→L38 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U095-WB-01: `Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[[label](https://example.com)-0-0]`
- U095-WB-02: `Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[`code\nnext line-0-0]`
- U095-WB-03: `Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[`code`-0-0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
