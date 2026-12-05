# U246 · `SubmissionValuesMixin.get_filter_options`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 178–183 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U246_SubmissionValuesMixin_get_filter_options.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
177      @classmethod
178      def get_filter_options(cls, event, user):
179          options = super().get_filter_options(event, user)
180          options["can_view_speakers"] = cls.get_can_view_speakers(event, user)
181          if user and user.pk and is_only_reviewer(user, event):
182              options["limit_tracks"] = user.get_reviewer_tracks(event)
183          return options
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L179–181: if user and user.pk and is_only_reviewer(user, event)"}
  B2["L182: options[#quot;limit_tracks#quot;] = user.get_reviewer_tracks(event)"]
  B3["L183: return options"]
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
| 1 | L181→L182 (Đúng) | U246-WB-02 |
| 2 | L181→L183 (Sai) | U246-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U246-WB-01 | user=None; only_reviewer=False | expected_limit=False ¦ assert options["base"] is True; assert "can_view_speakers" in options; assert options["limit_tracks"] == ["Track A"]; … (+1 assert) | L181→L183 (Sai) | Pass |
| U246-WB-02 | user=namespace(pk=2, has_perm=<function <lambda> at 0x00000229EAE0D8A0>, get_reviewe…; only_reviewer=True | expected_limit=True ¦ assert options["base"] is True; assert "can_view_speakers" in options; assert options["limit_tracks"] == ["Track A"]; … (+1 assert) | L181→L182 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U246-WB-01: `Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py::test_submission_values_mixin_get_filter_options[None-False-False]`
- U246-WB-02: `Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py::test_submission_values_mixin_get_filter_options[user3-True-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
