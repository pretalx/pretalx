# U380 · `SubmissionDelete.action_object_name`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 331–334 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U380_SubmissionDelete_action_object_name.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U380_SubmissionDelete_action_object_name.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
330      @property
331      def action_object_name(self):
332          if self.use_confirm_dialog:
333              return self.object.title
334          return ""
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L332: if self.use_confirm_dialog"}
  B2["L333: return self.object.title"]
  B3["L334: return #quot;#quot;"]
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
| 1 | L332→L333 (Đúng) | U380-WB-01 |
| 2 | L332→L334 (Sai) | U380-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U380-WB-01 | Kịch bản dựng trong test: submission delete action object name | assert view.action_object_name == "My Talk"; assert view.action_object_name == "" | L332→L333 (Đúng); L332→L334 (Sai) | Pass |

Test tương ứng (pytest node id):

- U380-WB-01: `Unit/bo_test_c2/test_U380_SubmissionDelete_action_object_name.py::test_submission_delete_action_object_name`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
