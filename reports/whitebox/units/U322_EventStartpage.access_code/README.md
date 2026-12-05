# U322 · `EventStartpage.access_code`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/event.py`](../../../../src/pretalx/cfp/views/event.py) dòng 51–56 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U322_EventStartpage_access_code.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U322_EventStartpage_access_code.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
49      @context
50      @cached_property
51      def access_code(self):
52          code = self.request.GET.get("access_code")
53          if code:
54              return self.request.event.submitter_access_codes.filter(
55                  code__iexact=code
56              ).first()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L52–53: if code"}
  B2["L54: return self.request.event.submitter_access_codes.filter("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L53→L54 (Đúng) | U322-WB-01 |
| 2 | L53→thoát hàm (Sai) | U322-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U322-WB-01 | Kịch bản dựng trong test: event startpage access code returns matching code | assert result is expected; assert query.filter_kwargs == {"code__iexact": "VIP2026"} | L53→L54 (Đúng) | Pass |
| U322-WB-02 | url='/?access_code=' | assert result is None; assert query.filter_kwargs is None | L53→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U322-WB-01: `Unit/bo_test_c2/test_U322_EventStartpage_access_code.py::test_event_startpage_access_code_returns_matching_code`
- U322-WB-02: `Unit/bo_test_c2/test_U322_EventStartpage_access_code.py::test_event_startpage_access_code_returns_none_when_missing_or_empty[/?access_code=]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
