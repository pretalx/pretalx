# U257 · `version_prefix`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/widget.py`](../../../../src/pretalx/agenda/views/widget.py) dòng 65–71 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U257_version_prefix.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U257_version_prefix.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
65  def version_prefix(request, event, version=None):
66      """On non-versioned pages, we want cache-invalidation on schedule
67      release.
68      """
69      if not version and request.event.current_schedule:
70          return request.event.current_schedule.version
71      return version
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L69: if not version and request.event.current_schedule"}
  B2["L70: return request.event.current_schedule.version"]
  B3["L71: return version"]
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
| 1 | L69→L70 (Đúng) | U257-WB-01 |
| 2 | L69→L71 (Sai) | U257-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U257-WB-01 | version=''; current_schedule=namespace(version='2.0') | expected='2.0' ¦ assert result == expected | L69→L70 (Đúng) | Pass |
| U257-WB-02 | version='1.5'; current_schedule=namespace(version='2.0') | expected='1.5' ¦ assert result == expected | L69→L71 (Sai) | Pass |

Test tương ứng (pytest node id):

- U257-WB-01: `Unit/bo_test_c2/test_U257_version_prefix.py::test_version_prefix_branches[-current_schedule1-2.0]`
- U257-WB-02: `Unit/bo_test_c2/test_U257_version_prefix.py::test_version_prefix_branches[1.5-current_schedule2-1.5]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
