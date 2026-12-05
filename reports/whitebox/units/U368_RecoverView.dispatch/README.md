# U368 · `RecoverView.dispatch`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 1/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/auth.py`](../../../../src/pretalx/orga/views/auth.py) dòng 126–131 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U368_RecoverView_dispatch.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U368_RecoverView_dispatch.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
126      def dispatch(self, request, *args, **kwargs):
127          try:
128              self.user = self.get_user()
129          except User.DoesNotExist:
130              return self.token_invalid()
131          return super().dispatch(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L127–131: try: … return super().dispatch(reque…"]
  B2["L129–130: except User.DoesNotExist: … return self.token_invalid()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định duy nhất là khớp `except`; coverage.py không coi `try/except` là nhánh.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `except User.DoesNotExist` (L129) | except | khớp: U368-WB-01 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U368-WB-01 | Kịch bản dựng trong test: recover view dispatch handles missing user | assert result == "invalid-token-response"; assert view.user is None | except User.DoesNotExist = khớp | Pass |

Test tương ứng (pytest node id):

- U368-WB-01: `Unit/bo_test_c2/test_U368_RecoverView_dispatch.py::test_recover_view_dispatch_handles_missing_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
