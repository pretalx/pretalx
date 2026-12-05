# U286 · `SubmissionValuesMixin._anonymisable`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 131–134 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U286_SubmissionValuesMixin__anonymisable.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U286_SubmissionValuesMixin__anonymisable.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
131      def _anonymisable(self, record, attribute):
132          if not self.can_view_speakers and record.is_anonymised:
133              return record.get_anonymised(attribute)
134          return getattr(record, attribute)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L132: if not self.can_view_speakers and record.is_anonymised"}
  B2["L133: return record.get_anonymised(attribute)"]
  B3["L134: return getattr(record, attribute)"]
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
| 1 | L132→L133 (Đúng) | U286-WB-02 |
| 2 | L132→L134 (Sai) | U286-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U286-WB-01 | can_view_speakers=False; is_anonymised=False | expected='raw-title' ¦ assert table._anonymisable(record, "title") == expected | L132→L134 (Sai) | Pass |
| U286-WB-02 | can_view_speakers=False; is_anonymised=True | expected='anon-title' ¦ assert table._anonymisable(record, "title") == expected | L132→L133 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U286-WB-01: `Unit/bo_test_c2/test_U286_SubmissionValuesMixin__anonymisable.py::test_submission_values_mixin_anonymisable[False-False-raw-title]`
- U286-WB-02: `Unit/bo_test_c2/test_U286_SubmissionValuesMixin__anonymisable.py::test_submission_values_mixin_anonymisable[False-True-anon-title]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
