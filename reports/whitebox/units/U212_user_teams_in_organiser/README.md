# U212 · `user_teams_in_organiser`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 8/8 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/domain/queries/team.py`](../../../../src/pretalx/event/domain/queries/team.py) dòng 54–67 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U212_user_teams_in_organiser.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U212_user_teams_in_organiser.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
54  def user_teams_in_organiser(user, organiser, **filters):
55      """The user's teams within ``organiser``, optionally narrowed by extra
56      field filters (e.g. ``can_change_teams=True``).
57  
58      Used by predicates that need to look up team-granted permissions on an
59      organiser without an event in scope, where the cached
60      ``get_permissions_for_event`` does not apply.
61      """
62      return [
63          team
64          for team in user.cached_teams
65          if team.organiser_id == organiser.pk
66          and all(getattr(team, field) == value for field, value in filters.items())
67      ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L62: return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for team in user.cached_teams` (L64) | vòng lặp for | lặp: U212-WB-01 | thoát: U212-WB-01 |
| 2 | `team.organiser_id == organiser.pk` (L65) | lọc comprehension | Đúng: U212-WB-01 | Sai: U212-WB-01 |
| 3 | `all(getattr(team, field) == value for field, value in filters.items())` (L66) | lọc comprehension | Đúng: U212-WB-01 | Sai: U212-WB-01 |
| 4 | `for field, value in filters.items()` (L66) | vòng lặp for | lặp: U212-WB-01 | thoát: U212-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U212-WB-01 | Kịch bản dựng trong test: filters by organiser and extra fields | assert user_teams_in_organiser(user, organiser, can_change_teams=True) == [matching]; assert user_teams_in_organiser(user, organiser) == [matching, wrong_flag] | for team in user.cached_teams = lặp; for team in user.cached_teams = thoát; team.organiser_id == organiser.pk = Sai; team.organiser_id == organiser.pk = Đúng; all(getattr(team, field) == value for field, valu… = Sai; all(getattr(team, field) == value for field, valu… = Đúng; for field, value in filters.items() = lặp; for field, value in filters.items() = thoát | Pass |

Test tương ứng (pytest node id):

- U212-WB-01: `Unit/bo_test_c2/test_U212_user_teams_in_organiser.py::test_user_teams_in_organiser_filters_by_organiser_and_extra_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
