# U237 · `detect_markdown`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/text/diff.py`](../../../../src/pretalx/common/text/diff.py) dòng 32–36 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_common_tt_history_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_history_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
32  def detect_markdown(text):
33      if not text or not isinstance(text, str):
34          return False
35  
36      return any(pattern.search(text) for pattern in _MARKDOWN_INDICATORS)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L33: if not text or not isinstance(text, str)"}
  B2["L34: return False"]
  B3["L36: return any(pattern.search(text) for pattern in _MARKDOWN_IN…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L33→L34 (Đúng) | U237-WB-01 |
| 2 | L33→L36 (Sai) | U237-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U237-WB-01 | Kịch bản dựng trong test: change row localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L33→L34 (Đúng); L33→L36 (Sai) | Pass |

Test tương ứng (pytest node id):

- U237-WB-01: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_localized_dict_diffs`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
