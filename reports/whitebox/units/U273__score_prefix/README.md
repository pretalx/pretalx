# U273 · `_score_prefix`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/receivers.py`](../../../../src/pretalx/common/receivers.py) dòng 29–33 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_common_receivers_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_receivers_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
29  def _score_prefix(name):
30      for prefix in ("score_", "independent_score_"):
31          if name.startswith(prefix):
32              return prefix
33      return None
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L30: for prefix in ('score_', 'independent_score_')"}
  B2{"L31: if name.startswith(prefix)"}
  B3["L32: return prefix"]
  B4["L33: return None"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> B4
  B2 -- Sai --> B1
  B2 -- Đúng --> B3
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L30→L31 (lặp) | U273-WB-02, U273-WB-01 |
| 2 | L30→L33 (thoát vòng lặp) | U273-WB-02 |
| 3 | L31→L30 (Sai) | U273-WB-02, U273-WB-01 |
| 4 | L31→L32 (Đúng) | U273-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U273-WB-01 | name='independent_score_7' | expected='independent_score_' ¦ assert _score_prefix(name) == expected | L30→L31 (lặp); L31→L30 (Sai); L31→L32 (Đúng) | Pass |
| U273-WB-02 | name='other' | expected=None ¦ assert _score_prefix(name) == expected | L30→L31 (lặp); L30→L33 (thoát vòng lặp); L31→L30 (Sai) | Pass |

Test tương ứng (pytest node id):

- U273-WB-01: `Unit/whitebox/test_common_receivers_units.py::test_score_prefix_matches_known_prefixes[independent_score_7-independent_score_]`
- U273-WB-02: `Unit/whitebox/test_common_receivers_units.py::test_score_prefix_matches_known_prefixes[other-None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
