# U213 · `can_view_speaker_names`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/rules.py`](../../../../src/pretalx/orga/rules.py) dòng 8–18 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 6 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (đồ thị có P = 2 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U213_can_view_speaker_names.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U213_can_view_speaker_names.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 7  @rules.predicate
 8  def can_view_speaker_names(user, obj):
 9      """ONLY in use with users who don't have change permissions."""
10      from pretalx.event.domain.queries.team import user_reviewer_teams_in_event  # noqa: PLC0415 -- predicate
11  
12      event = obj.event
13      reviewer_teams = user_reviewer_teams_in_event(user, event)
14      if reviewer_teams and all(team.force_hide_speaker_names for team in reviewer_teams):
15          return False
16      return bool(
17          event.active_review_phase and event.active_review_phase.can_see_speaker_names
18      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L10: from pretalx.event.domain.queries.team import user_reviewer…"]
  B2{"L12–14: if reviewer_teams and all((team.force_hide_speaker_names fo…"}
  B3["L15: return False"]
  B4["L16: return bool("]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L14→L15 (Đúng) | U213-WB-01 |
| 2 | L14→L16 (Sai) | U213-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U213-WB-01 | teams=[namespace(force_hide_speaker_names=True)]; phase=namespace(can_see_speaker_names=True) | expected=False ¦ assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L15 (Đúng) | Pass |
| U213-WB-02 | teams=[namespace(force_hide_speaker_names=False)]; phase=namespace(can_see_speaker_names=True) | expected=True ¦ assert can_view_speaker_names(SimpleNamespace(pk=1), obj) is expected | L14→L16 (Sai) | Pass |

Test tương ứng (pytest node id):

- U213-WB-01: `Unit/bo_test_c2/test_U213_can_view_speaker_names.py::test_can_view_speaker_names_branches[teams0-phase0-False]`
- U213-WB-02: `Unit/bo_test_c2/test_U213_can_view_speaker_names.py::test_can_view_speaker_names_branches[teams1-phase1-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
