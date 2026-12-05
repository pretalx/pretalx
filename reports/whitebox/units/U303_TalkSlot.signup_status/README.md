# U303 · `TalkSlot.signup_status`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/models/slot.py`](../../../../src/pretalx/schedule/models/slot.py) dòng 201–206 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U303_TalkSlot_signup_status.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U303_TalkSlot_signup_status.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
200      @cached_property
201      def signup_status(self) -> str | None:
202          if hasattr(self, "_annotated_signup_status"):
203              return self._annotated_signup_status
204          if not self.submission_id:
205              return None
206          return self.submission.signup_status
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L202: if hasattr(self, '_annotated_signup_status')"}
  B2["L203: return self._annotated_signup_status"]
  B3{"L204: if not self.submission_id"}
  B4["L205: return None"]
  B5["L206: return self.submission.signup_status"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L202→L203 (Đúng) | U303-WB-01 |
| 2 | L202→L204 (Sai) | U303-WB-01 |
| 3 | L204→L205 (Đúng) | U303-WB-01 |
| 4 | L204→L206 (Sai) | U303-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U303-WB-01 | Kịch bản dựng trong test: talk slot signup status branches | assert TalkSlot.signup_status.func(annotated) == "waiting"; assert TalkSlot.signup_status.func(no_sub) is None; assert TalkSlot.signup_status.func(with_sub) == "available" | L202→L203 (Đúng); L202→L204 (Sai); L204→L205 (Đúng); L204→L206 (Sai) | Pass |

Test tương ứng (pytest node id):

- U303-WB-01: `Unit/bo_test_c2/test_U303_TalkSlot_signup_status.py::test_talk_slot_signup_status_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
