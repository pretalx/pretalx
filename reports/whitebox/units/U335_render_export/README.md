# U335 · `render_export`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 414–421 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_common_tables_export_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tables_export_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
414  def render_export(event, user, config, file):
415      serializer_class = get_table_serializer(event, config.get("serializer"))
416      if serializer_class is None:
417          raise ExportError("unknown format")
418      serializer = serializer_class(event, options=config.get("serializer_options"))
419      with timezone.override(event.tz):
420          table = build_export_table(event, user, config)
421          serializer.export(table, file)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L415–416: if serializer_class is None"}
  B2["L417: raise ExportError(#quot;unknown format#quot;)"]
  B3["L418–421: serializer = serializer_class… … serializer.export(table, file)"]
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
| 1 | L416→L417 (Đúng) | U335-WB-02 |
| 2 | L416→L418 (Sai) | U335-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U335-WB-01 | Kịch bản dựng trong test: success | assert calls == [ ("init", event, {"delimiter": ";"}), ("build", tz), ("export", fake_table, out, tz), ] | L416→L418 (Sai) | Pass |
| U335-WB-02 | Kịch bản dựng trong test: unknown format raises | ném export.ExportError | L416→L417 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U335-WB-01: `Unit/whitebox/test_common_tables_export_units.py::test_render_export_success`
- U335-WB-02: `Unit/whitebox/test_common_tables_export_units.py::test_render_export_unknown_format_raises`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
