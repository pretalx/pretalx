# U289 · `QuestionView.get_generic_title`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 279–287 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U289_QuestionView_get_generic_title.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
279      def get_generic_title(self, instance=None):
280          if instance:
281              return (
282                  _("Custom field")
283                  + f" {phrases.base.quotation_open}{instance.question}{phrases.base.quotation_close}"
284              )
285          if self.action == "create":
286              return _("New custom field")
287          return _("Custom fields")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L280: if instance"}
  B2["L281: return ("]
  B3{"L285: if self.action == 'create'"}
  B4["L286: return _(#quot;New custom field#quot;)"]
  B5["L287: return _(#quot;Custom fields#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L280→L281 (Đúng) | U289-WB-03 |
| 2 | L280→L285 (Sai) | U289-WB-02, U289-WB-01 |
| 3 | L285→L286 (Đúng) | U289-WB-01 |
| 4 | L285→L287 (Sai) | U289-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U289-WB-01 | instance=None; action='create' | expected_substr='New custom field' ¦ assert expected_substr in title | L280→L285 (Sai); L285→L286 (Đúng) | Pass |
| U289-WB-02 | instance=None; action='list' | expected_substr='Custom fields' ¦ assert expected_substr in title | L280→L285 (Sai); L285→L287 (Sai) | Pass |
| U289-WB-03 | instance=namespace(question='T-Shirt'); action='detail' | expected_substr='T-Shirt' ¦ assert expected_substr in title | L280→L281 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U289-WB-01: `Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[None-create-New custom field]`
- U289-WB-02: `Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[None-list-Custom fields]`
- U289-WB-03: `Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[instance0-detail-T-Shirt]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
