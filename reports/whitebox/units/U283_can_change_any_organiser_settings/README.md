# U283 · `can_change_any_organiser_settings`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/rules.py`](../../../../src/pretalx/event/rules.py) dòng 67–70 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U283_can_change_any_organiser_settings.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
66  @rules.predicate
67  def can_change_any_organiser_settings(user, obj):
68      return user.is_administrator or any(
69          team.can_change_organiser_settings for team in user.cached_teams
70      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L68: return user.is_administrator or any("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `user.is_administrator` (L68) | toán hạng or | Đúng: U283-WB-02 | Sai: U283-WB-01 |
| 2 | `for team in user.cached_teams` (L69) | vòng lặp for | lặp: U283-WB-01 | thoát: U283-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U283-WB-01 | is_admin=False; teams=[namespace(can_change_organiser_settings=False)] | expected=False ¦ assert can_change_any_organiser_settings(user, None) is expected | user.is_administrator = Sai; for team in user.cached_teams = lặp; for team in user.cached_teams = thoát | Pass |
| U283-WB-02 | is_admin=True; teams=[] | expected=True ¦ assert can_change_any_organiser_settings(user, None) is expected | user.is_administrator = Đúng | Pass |

Test tương ứng (pytest node id):

- U283-WB-01: `Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py::test_can_change_any_organiser_settings[False-teams2-False]`
- U283-WB-02: `Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py::test_can_change_any_organiser_settings[True-teams0-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
