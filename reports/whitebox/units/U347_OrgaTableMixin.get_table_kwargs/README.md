# U347 · `OrgaTableMixin.get_table_kwargs`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 704–710 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U347_OrgaTableMixin_get_table_kwargs.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
704      def get_table_kwargs(self):
705          kwargs = super().get_table_kwargs()
706          kwargs["event"] = getattr(self.request, "event", None)
707          kwargs["user"] = getattr(self.request, "user", None)
708          if filterset := getattr(self, "filterset", None):
709              kwargs["filterset"] = filterset
710          return kwargs
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L705–708: if (filterset := getattr(self, 'filterset', None))"}
  B2["L709: kwargs[#quot;filterset#quot;] = filterset"]
  B3["L710: return kwargs"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L708→L709 (Đúng) | U347-WB-01 |
| 2 | L708→L710 (Sai) | U347-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U347-WB-01 | filterset='FS' | expect_filterset=True ¦ assert kwargs["existing"] == 1; assert kwargs["event"] == "EVT"; assert kwargs["user"] == "USR"; … (+2 assert) | L708→L709 (Đúng) | Pass |
| U347-WB-02 | filterset=None | expect_filterset=False ¦ assert kwargs["existing"] == 1; assert kwargs["event"] == "EVT"; assert kwargs["user"] == "USR"; … (+2 assert) | L708→L710 (Sai) | Pass |

Test tương ứng (pytest node id):

- U347-WB-01: `Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py::test_orga_table_mixin_get_table_kwargs[FS-True]`
- U347-WB-02: `Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py::test_orga_table_mixin_get_table_kwargs[None-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
