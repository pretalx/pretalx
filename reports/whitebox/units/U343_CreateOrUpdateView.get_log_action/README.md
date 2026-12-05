# U343 · `CreateOrUpdateView.get_log_action`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 190–191 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U343_CreateOrUpdateView_get_log_action.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
190      def get_log_action(self):
191          return ".create" if self.permission_action == "create" else ".update"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L191: return #quot;.create#quot; if self.permission_action == #quot;create#quot; else…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.permission_action == "create"` (L191) | biểu thức ba ngôi | Đúng: U343-WB-01 | Sai: U343-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U343-WB-01 | permission_action='create' | expected='.create' ¦ assert view.get_log_action() == expected | self.permission_action == "create" = Đúng | Pass |
| U343-WB-02 | permission_action='update' | expected='.update' ¦ assert view.get_log_action() == expected | self.permission_action == "create" = Sai | Pass |

Test tương ứng (pytest node id):

- U343-WB-01: `Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py::test_create_or_update_view_get_log_action[create-.create]`
- U343-WB-02: `Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py::test_create_or_update_view_get_log_action[update-.update]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
