# U358 · `RemoveSpeakerForm.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/submission.py`](../../../../src/pretalx/orga/forms/submission.py) dòng 45–48 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U358_RemoveSpeakerForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U358_RemoveSpeakerForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
45      def __init__(self, *args, can_delete_profile=False, **kwargs):
46          super().__init__(*args, **kwargs)
47          if not can_delete_profile:
48              self.fields.pop("delete_profile")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L46–47: if not can_delete_profile"}
  B2["L48: self.fields.pop(#quot;delete_profile#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L47→L48 (Đúng) | U358-WB-01 |
| 2 | L47→thoát hàm (Sai) | U358-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U358-WB-01 | Kịch bản dựng trong test: remove speaker form init keeps or pops delete profile | assert "delete_profile" not in form_without_delete.fields; assert "delete_profile" in form_with_delete.fields | L47→L48 (Đúng); L47→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U358-WB-01: `Unit/bo_test_c2/test_U358_RemoveSpeakerForm___init.py::test_remove_speaker_form_init_keeps_or_pops_delete_profile`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
