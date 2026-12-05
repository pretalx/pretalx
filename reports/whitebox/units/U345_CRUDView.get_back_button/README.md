# U345 · `CRUDView.get_back_button`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 540–541 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U345_CRUDView_get_back_button.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U345_CRUDView_get_back_button.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
540      def get_back_button(self):
541          return back_button(self.next_url or self.reverse("list"))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L541: return back_button(self.next_url or self.reverse(#quot;list#quot;))"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.next_url` (L541) | toán hạng or | Đúng: U345-WB-01 | Sai: U345-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U345-WB-01 | next_url='/back-here/' | expected_url='/back-here/' ¦ assert view.get_back_button() == f"btn:{expected_url}" | self.next_url = Đúng | Pass |
| U345-WB-02 | next_url=None | expected_url='/list-url/' ¦ assert view.get_back_button() == f"btn:{expected_url}" | self.next_url = Sai | Pass |

Test tương ứng (pytest node id):

- U345-WB-01: `Unit/bo_test_c2/test_U345_CRUDView_get_back_button.py::test_crud_view_get_back_button[/back-here/-/back-here/]`
- U345-WB-02: `Unit/bo_test_c2/test_U345_CRUDView_get_back_button.py::test_crud_view_get_back_button[None-/list-url/]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
