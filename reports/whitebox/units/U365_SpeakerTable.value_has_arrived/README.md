# U365 · `SpeakerTable.value_has_arrived`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/speaker.py`](../../../../src/pretalx/orga/tables/speaker.py) dòng 285–288 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U365_SpeakerTable_value_has_arrived.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
285      def value_has_arrived(self, record):
286          if not record.accepted_submission_count:
287              return None
288          return record.has_arrived
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L286: if not record.accepted_submission_count"}
  B2["L287: return None"]
  B3["L288: return record.has_arrived"]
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
| 1 | L286→L287 (Đúng) | U365-WB-01 |
| 2 | L286→L288 (Sai) | U365-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U365-WB-01 | accepted_submission_count=0; has_arrived=True | expected=None ¦ assert table.value_has_arrived(record) is expected | L286→L287 (Đúng) | Pass |
| U365-WB-02 | accepted_submission_count=1; has_arrived=False | expected=False ¦ assert table.value_has_arrived(record) is expected | L286→L288 (Sai) | Pass |

Test tương ứng (pytest node id):

- U365-WB-01: `Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py::test_speaker_table_value_has_arrived[0-True-None]`
- U365-WB-02: `Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py::test_speaker_table_value_has_arrived[1-False-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
