# U363 · `TrackTable.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/cfp.py`](../../../../src/pretalx/orga/tables/cfp.py) dòng 181–185 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U363_TrackTable___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U363_TrackTable___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
181      def __init__(self, *args, **kwargs):
182          super().__init__(*args, **kwargs)
183          self.exclude = list(self.exclude)
184          if not self.event.get_feature_flag("attendee_signup"):
185              self.exclude.append("attendee_signup_required")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L182–184: if not self.event.get_feature_flag('attendee_signup')"}
  B2["L185: self.exclude.append(#quot;attendee_signup_required#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L184→L185 (Đúng) | U363-WB-01 |
| 2 | L184→thoát hàm (Sai) | U363-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U363-WB-01 | attendee_signup=False | expected_excluded=['attendee_signup_required'] ¦ assert table.exclude == expected_excluded | L184→L185 (Đúng) | Pass |
| U363-WB-02 | attendee_signup=True | expected_excluded=[] ¦ assert table.exclude == expected_excluded | L184→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U363-WB-01: `Unit/bo_test_c2/test_U363_TrackTable___init.py::test_track_table_init_attendee_signup_exclude[False-expected_excluded1]`
- U363-WB-02: `Unit/bo_test_c2/test_U363_TrackTable___init.py::test_track_table_init_attendee_signup_exclude[True-expected_excluded0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
