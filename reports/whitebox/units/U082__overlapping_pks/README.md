# U082 · `_overlapping_pks`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/warnings.py`](../../../../src/pretalx/schedule/domain/warnings.py) dòng 239–261 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 16 nút, E = 24 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 24 − 16 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 1 |
| File test | [`test_schedule_domain_warnings_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_warnings_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
239  def _overlapping_pks(entries, subset_pks):
240      """Yield pks from ``entries`` that overlap another entry.
241  
242      With ``subset_pks=None``, yields both pks of every overlapping pair
243      (full pairwise scan). With a ``subset_pks`` set, yields only those pks
244      in the subset that overlap anything — each yielded at most once.
245      """
246      if subset_pks is None:
247          for i, (pk_a, start_a, end_a) in enumerate(entries):
248              for pk_b, start_b, end_b in entries[i + 1 :]:
249                  if start_a < end_b and start_b < end_a:
250                      yield pk_a
251                      yield pk_b
252          return
253      for pk_a, start_a, end_a in entries:
254          if pk_a not in subset_pks:
255              continue
256          for pk_b, start_b, end_b in entries:
257              if pk_b == pk_a:
258                  continue
259              if start_a < end_b and start_b < end_a:
260                  yield pk_a
261                  break
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L246: if subset_pks is None"}
  B2{"L247: for (i, (pk_a, start_a, end_a)) in enumerate(entries)"}
  B3{"L248: for (pk_b, start_b, end_b) in entries[i + 1:]"}
  B4{"L249: if start_a #lt; end_b and start_b #lt; end_a"}
  B5["L250–251: yield pk_a … yield pk_b"]
  B6["L252: return"]
  B7{"L253: for (pk_a, start_a, end_a) in entries"}
  B8{"L254: if pk_a not in subset_pks"}
  B9["L255: continue"]
  B10{"L256: for (pk_b, start_b, end_b) in entries"}
  B11{"L257: if pk_b == pk_a"}
  B12["L258: continue"]
  B13{"L259: if start_a #lt; end_b and start_b #lt; end_a"}
  B14["L260–261: yield pk_a … break"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- thoát vòng lặp --> B2
  B3 -- lặp --> B4
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> B3
  B6 --> EXIT
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B7
  B10 -- thoát vòng lặp --> B7
  B10 -- lặp --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B10
  B13 -- Sai --> B10
  B13 -- Đúng --> B14
  B14 --> B7
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L246→L247 (Đúng) | U082-WB-01 |
| 2 | L246→L253 (Sai) | U082-WB-01 |
| 3 | L247→L248 (lặp) | U082-WB-01 |
| 4 | L247→L252 (thoát vòng lặp) | U082-WB-01 |
| 5 | L248→L247 (thoát vòng lặp) | U082-WB-01 |
| 6 | L248→L249 (lặp) | U082-WB-01 |
| 7 | L249→L248 (Sai) | U082-WB-01 |
| 8 | L249→L250 (Đúng) | U082-WB-01 |
| 9 | L253→L254 (lặp) | U082-WB-01 |
| 10 | L253→thoát hàm (thoát vòng lặp) | U082-WB-01 |
| 11 | L254→L255 (Đúng) | U082-WB-01 |
| 12 | L254→L256 (Sai) | U082-WB-01 |
| 13 | L256→L253 (thoát vòng lặp) | U082-WB-01 |
| 14 | L256→L257 (lặp) | U082-WB-01 |
| 15 | L257→L258 (Đúng) | U082-WB-01 |
| 16 | L257→L259 (Sai) | U082-WB-01 |
| 17 | L259→L256 (Sai) | U082-WB-01 |
| 18 | L259→L260 (Đúng) | U082-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U082-WB-01 | Kịch bản dựng trong test: full scan and subset scan | assert list(warnings_domain._overlapping_pks(entries, None)) == [1, 2]; assert list(warnings_domain._overlapping_pks(entries, {1, 3})) == [1]; assert list(warnings_domain._overlapping_pks(entries, {3})) == [] | L246→L247 (Đúng); L246→L253 (Sai); L247→L248 (lặp); L247→L252 (thoát vòng lặp); L248→L247 (thoát vòng lặp); L248→L249 (lặp); L249→L248 (Sai); L249→L250 (Đúng); L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp); L254→L255 (Đúng); L254→L256 (Sai); L256→L253 (thoát vòng lặp); L256→L257 (lặp); L257→L258 (Đúng); L257→L259 (Sai); L259→L256 (Sai); L259→L260 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U082-WB-01: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_overlapping_pks_full_scan_and_subset_scan`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
