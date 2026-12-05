# U194 · `update_review_phase`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/review.py`](../../../../src/pretalx/submission/domain/review.py) dòng 94–112 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_submission_domain_review_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_review_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 94  def update_review_phase(event):
 95      """Advance ``event`` to the next review phase if the current one has
 96      ended (or has not started yet).
 97  
 98      Returns the now-active phase, or ``None`` when no phase is active.
 99      """
100      _now = now()
101      phase = event.active_review_phase
102      if phase:
103          if _is_within_window(phase, _now):
104              return phase
105          phase.is_active = False
106          phase.save()
107      next_phase = next(
108          (p for p in event.review_phases.all() if _is_within_window(p, _now)), None
109      )
110      if next_phase:
111          activate_review_phase(next_phase)
112          return next_phase
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L100–102: if phase"}
  B2{"L103: if _is_within_window(phase, _now)"}
  B3["L104: return phase"]
  B4["L105–106: phase.is_active = False … phase.save()"]
  B5{"L107–110: if next_phase"}
  B6["L111–112: activate_review_phase(next_ph… … return next_phase"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L102→L103 (Đúng) | U194-WB-01, U194-WB-03 |
| 2 | L102→L107 (Sai) | U194-WB-02 |
| 3 | L103→L104 (Đúng) | U194-WB-03 |
| 4 | L103→L105 (Sai) | U194-WB-01 |
| 5 | L110→L111 (Đúng) | U194-WB-01 |
| 6 | L110→thoát hàm (Sai) | U194-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U194-WB-01 | Kịch bản dựng trong test: deactivates expired phase and activates next | assert expired_phase.is_active is False; assert saved == [True]; assert activated == [next_phase]; … (+1 assert) | L102→L103 (Đúng); L103→L105 (Sai); L110→L111 (Đúng) | Pass |
| U194-WB-02 | Kịch bản dựng trong test: returns none when no active or matching phase | assert result is None | L102→L107 (Sai); L110→thoát hàm (Sai) | Pass |
| U194-WB-03 | Kịch bản dựng trong test: keeps active phase when within window | assert result is active_phase | L102→L103 (Đúng); L103→L104 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U194-WB-01: `Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_deactivates_expired_phase_and_activates_next`
- U194-WB-02: `Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_returns_none_when_no_active_or_matching_phase`
- U194-WB-03: `Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_keeps_active_phase_when_within_window`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
