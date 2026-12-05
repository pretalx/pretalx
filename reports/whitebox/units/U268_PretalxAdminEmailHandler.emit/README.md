# U268 · `PretalxAdminEmailHandler.emit`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/exceptions.py`](../../../../src/pretalx/common/exceptions.py) dòng 110–114 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U268_PretalxAdminEmailHandler_emit.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
110      def emit(self, record):
111          request = getattr(record, "request", None)
112          if request and request.path == "/500":
113              return None
114          return super().emit(record)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L111–112: if request and request.path == '/500'"}
  B2["L113: return None"]
  B3["L114: return super().emit(record)"]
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
| 1 | L112→L113 (Đúng) | U268-WB-02 |
| 2 | L112→L114 (Sai) | U268-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U268-WB-01 | Kịch bản dựng trong test: admin email handler emit forwards other records | assert handler.emit(record_other) == "sent"; assert handler.emit(record_no_req) == "sent"; assert super_calls == [record_other, record_no_req] | L112→L114 (Sai) | Pass |
| U268-WB-02 | Kịch bản dựng trong test: admin email handler emit skips 500 path | assert handler.emit(record_500) is None; assert super_calls == [] | L112→L113 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U268-WB-01: `Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py::test_admin_email_handler_emit_forwards_other_records`
- U268-WB-02: `Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py::test_admin_email_handler_emit_skips_500_path`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
