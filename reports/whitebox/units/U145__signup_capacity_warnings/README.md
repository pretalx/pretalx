# U145 · `_signup_capacity_warnings`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/warnings.py`](../../../../src/pretalx/schedule/domain/warnings.py) dòng 138–168 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_U145_signup_capacity_warnings.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U145_signup_capacity_warnings.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
138  def _signup_capacity_warnings(talk):
139      if (
140          not talk.schedule.event.get_feature_flag("attendee_signup")
141          or not talk.room
142          or not talk.room.capacity
143      ):
144          return []
145      annotated = getattr(talk, "_annotated_requires_signup", None)
146      if annotated is None:
147          annotated = talk.submission.requires_signup
148      if not annotated:
149          return []
150      capacity = talk.submission.attendee_signup_capacity
151      if capacity is None or talk.room.capacity >= capacity:
152          return []
153      return [
154          {
155              "type": "signup_room_too_small",
156              "message": str(
157                  _(
158                      "Room {room_name} has less space ({room_cap}) "
159                      "than the session’s signup capacity ({session_cap})."
160                  )
161              ).format(
162                  room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}",
163                  room_cap=talk.room.capacity,
164                  session_cap=capacity,
165              ),
166              "url": talk.submission.orga_urls.base,
167          }
168      ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L139: if not talk.schedule.event.get_feature_flag('attendee_signu…"}
  B2["L144: return []"]
  B3{"L145–146: if annotated is None"}
  B4["L147: annotated = talk.submission.requires_signup"]
  B5{"L148: if not annotated"}
  B6["L149: return []"]
  B7{"L150–151: if capacity is None or talk.room.capacity #gt;= capacity"}
  B8["L152: return []"]
  B9["L153: return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L139→L144 (Đúng) | U145-WB-03 |
| 2 | L139→L145 (Sai) | U145-WB-04, U145-WB-01, U145-WB-02 |
| 3 | L146→L147 (Đúng) | U145-WB-01 |
| 4 | L146→L148 (Sai) | U145-WB-04, U145-WB-02 |
| 5 | L148→L149 (Đúng) | U145-WB-02 |
| 6 | L148→L150 (Sai) | U145-WB-04, U145-WB-01 |
| 7 | L151→L152 (Đúng) | U145-WB-01 |
| 8 | L151→L153 (Sai) | U145-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U145-WB-01 | flag=True; room=namespace(name='R', capacity=10); requires_signup=True; annotated=None; cap=None | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L147 (Đúng); L148→L150 (Sai); L151→L152 (Đúng) | Pass |
| U145-WB-02 | flag=True; room=namespace(name='R', capacity=10); requires_signup=True; annotated=False; cap=20 | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L148 (Sai); L148→L149 (Đúng) | Pass |
| U145-WB-03 | flag=False; room=namespace(name='R', capacity=10); requires_signup=True; annotated=None; cap=20 | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L144 (Đúng) | Pass |
| U145-WB-04 | flag=True; room=namespace(name='R', capacity=10); requires_signup=False; annotated=True; cap=20 | expected_len=1 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L148 (Sai); L148→L150 (Sai); L151→L153 (Sai) | Pass |

Test tương ứng (pytest node id):

- U145-WB-01: `Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room5-True-None-None-0]`
- U145-WB-02: `Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room4-True-False-20-0]`
- U145-WB-03: `Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[False-room0-True-None-20-0]`
- U145-WB-04: `Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room7-False-True-20-1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
