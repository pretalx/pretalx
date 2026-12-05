# U305 · `submission_state_facets`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/queries/submission.py`](../../../../src/pretalx/submission/domain/queries/submission.py) dòng 196–215 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_submission_domain_queries_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_queries_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
196  def submission_state_facets(event, *, usable_states=None):
197      """Counts of submissions per state plus per pending state.
198  
199      Returns ``{state_value: count, "pending_state__<value>": count}``.
200      Both buckets honour ``usable_states`` so a "Pending accepted" total
201      that included submissions in unrelated states would not mislead.
202      """
203      qs = event.submissions.all()
204      if usable_states:
205          qs = qs.filter(state__in=usable_states)
206      counts = submission_field_counts(qs, "state")
207      counts.update(
208          {
209              f"pending_state__{value}": count
210              for value, count in submission_field_counts(
211                  qs.filter(pending_state__isnull=False), "pending_state"
212              ).items()
213          }
214      )
215      return counts
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L203–204: if usable_states"}
  B2["L205: qs = qs.filter(state__in=usable_states)"]
  B3["L206–215: counts = submission_field_cou… … return counts"]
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
| 1 | L204→L205 (Đúng) | U305-WB-01 |
| 2 | L204→L206 (Sai) | U305-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U305-WB-01 | Kịch bản dựng trong test: with and without usable states | assert res_all == {"submitted": 5}; assert res_usable == {"submitted": 3, "pending_state__accepted": 2} | L204→L205 (Đúng); L204→L206 (Sai) | Pass |

Test tương ứng (pytest node id):

- U305-WB-01: `Unit/whitebox/test_submission_domain_queries_submission_units.py::test_submission_state_facets_with_and_without_usable_states`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
