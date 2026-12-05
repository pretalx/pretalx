# U312 · `draw_ascii_schedule`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/ascii.py`](../../../../src/pretalx/agenda/views/ascii.py) dòng 249–252 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U312_draw_ascii_schedule.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U312_draw_ascii_schedule.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
249  def draw_ascii_schedule(data, output_format="table"):
250      if output_format == "list":
251          return draw_schedule_list(data)
252      return draw_schedule_grid(data, col_width=20)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L250: if output_format == 'list'"}
  B2["L251: return draw_schedule_list(data)"]
  B3["L252: return draw_schedule_grid(data, col_width=20)"]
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
| 1 | L250→L251 (Đúng) | U312-WB-01 |
| 2 | L250→L252 (Sai) | U312-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U312-WB-01 | output_format='list' | expected='list output' ¦ assert result == expected; assert calls == [("list", [])]; assert calls == [("grid", [], 20)] | L250→L251 (Đúng) | Pass |
| U312-WB-02 | output_format='table' | expected='grid output' ¦ assert result == expected; assert calls == [("list", [])]; assert calls == [("grid", [], 20)] | L250→L252 (Sai) | Pass |

Test tương ứng (pytest node id):

- U312-WB-01: `Unit/bo_test_c2/test_U312_draw_ascii_schedule.py::test_draw_ascii_schedule_selects_output_renderer[list-list output]`
- U312-WB-02: `Unit/bo_test_c2/test_U312_draw_ascii_schedule.py::test_draw_ascii_schedule_selects_output_renderer[table-grid output]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
