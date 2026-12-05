# U317 · `AnswerOptionViewSet.get_unversioned_serializer_class`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/question.py`](../../../../src/pretalx/api/views/question.py) dòng 196–199 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U317_AnswerOptionViewSet_get_unversioned_serializer_class.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U317_AnswerOptionViewSet_get_unversioned_serializer_class.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
196      def get_unversioned_serializer_class(self):
197          if self.action == "create":
198              return AnswerOptionCreateSerializer
199          return self.serializer_class
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L197: if self.action == 'create'"}
  B2["L198: return AnswerOptionCreateSerializer"]
  B3["L199: return self.serializer_class"]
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
| 1 | L197→L198 (Đúng) | U317-WB-01 |
| 2 | L197→L199 (Sai) | U317-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U317-WB-01 | Kịch bản dựng trong test: answer option get unversioned serializer class | assert ( view.get_unversioned_serializer_class() is question_views.AnswerOptionCreateSerializer ); assert view.get_unversioned_serializer_class() is view.serializer_class | L197→L198 (Đúng); L197→L199 (Sai) | Pass |

Test tương ứng (pytest node id):

- U317-WB-01: `Unit/bo_test_c2/test_U317_AnswerOptionViewSet_get_unversioned_serializer_class.py::test_answer_option_get_unversioned_serializer_class`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
