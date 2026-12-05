# U366 · `SpeakerTable.render_speaker_type`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/speaker.py`](../../../../src/pretalx/orga/tables/speaker.py) dòng 318–321 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U366_SpeakerTable_render_speaker_type.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
318      def render_speaker_type(self, record):
319          if record.is_managed:
320              return _("Managed")
321          return _("Self-managed")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L319: if record.is_managed"}
  B2["L320: return _(#quot;Managed#quot;)"]
  B3["L321: return _(#quot;Self-managed#quot;)"]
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
| 1 | L319→L320 (Đúng) | U366-WB-02 |
| 2 | L319→L321 (Sai) | U366-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U366-WB-01 | is_managed=False | expected='Self-managed' ¦ assert str(table.render_speaker_type(record)) == expected | L319→L321 (Sai) | Pass |
| U366-WB-02 | is_managed=True | expected='Managed' ¦ assert str(table.render_speaker_type(record)) == expected | L319→L320 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U366-WB-01: `Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py::test_speaker_table_render_speaker_type[False-Self-managed]`
- U366-WB-02: `Unit/bo_test_c2/test_U366_SpeakerTable_render_speaker_type.py::test_speaker_table_render_speaker_type[True-Managed]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
