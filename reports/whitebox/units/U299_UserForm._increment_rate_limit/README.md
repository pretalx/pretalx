# U299 · `UserForm._increment_rate_limit`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/auth.py`](../../../../src/pretalx/person/interfaces/forms/auth.py) dòng 348–353 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U299_UserForm__increment_rate_limit.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
348      def _increment_rate_limit(self):
349          if self.ratelimit_key:
350              try:
351                  cache.incr(self.ratelimit_key)
352              except ValueError:
353                  cache.set(self.ratelimit_key, 1, LOGIN_RATE_LIMIT_WINDOW)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L349: if self.ratelimit_key"}
  B2["L350–351: try: … cache.incr(self.ratelimit_key)"]
  B3["L352–353: except ValueError: … cache.set(self.ratelimit_key,…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L349→L350 (Đúng) | U299-WB-01 |
| 2 | L349→thoát hàm (Sai) | U299-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U299-WB-01 | Kịch bản dựng trong test: user form increment rate limit increments existing key | assert calls == [("incr", "rl:127.0.0.1")] | L349→L350 (Đúng) | Pass |
| U299-WB-02 | Kịch bản dựng trong test: user form increment rate limit without key | assert calls == [] | L349→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U299-WB-01: `Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py::test_user_form_increment_rate_limit_increments_existing_key`
- U299-WB-02: `Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py::test_user_form_increment_rate_limit_without_key`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
