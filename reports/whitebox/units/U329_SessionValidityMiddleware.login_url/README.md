# U329 · `SessionValidityMiddleware.login_url`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/security.py`](../../../../src/pretalx/common/middleware/security.py) dòng 95–97 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U329_SessionValidityMiddleware_login_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U329_SessionValidityMiddleware_login_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
94      @staticmethod
95      def login_url(request):
96          event = getattr(request, "event", None)
97          return str(event.orga_urls.login) if event else reverse("orga:login")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L96–97: event = getattr(request, #quo… … return str(event.orga_urls.lo…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `event` (L97) | biểu thức ba ngôi | Đúng: U329-WB-01 | Sai: U329-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U329-WB-01 | Kịch bản dựng trong test: session validity middleware login url | assert ( security_mod.SessionValidityMiddleware.login_url(req_without_event) == "/orga/login/" ); assert ( security_mod.SessionValidityMiddleware.login_url(req_with_event) == "/orga/event/e1/login/" ) | event = Sai; event = Đúng | Pass |

Test tương ứng (pytest node id):

- U329-WB-01: `Unit/bo_test_c2/test_U329_SessionValidityMiddleware_login_url.py::test_session_validity_middleware_login_url`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
