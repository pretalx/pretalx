# V2-347 · `ReviewSubmissionDelete.action_object_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 756–759)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_347_ReviewSubmissionDelete_action_object_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-347-WB-01 | `START → 1 → 2 → EXIT` | L757→L758 (Đúng) |
| P2 | V2-347-WB-02 | `START → 1 → 3 → EXIT` | L757→L759 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-347-WB-01 | P1 | `test_c2_branch_L757_to_L758_true` | view = ReviewSubmissionDelete(); view.object = SimpleNamespace(user=SimpleNamespace(pk=10, get_display_name=lambda: 'Jane'…; view.request = SimpleNamespace(user=SimpleNamespace(pk=20)) | assert str(view.action_object_name()) == "Jane's review" | L757→L758 (Đúng) | Pass |
| V2-347-WB-02 | P2 | `test_c2_branch_L757_to_L759_false_same_user_and_none` | user = SimpleNamespace(pk=10, get_display_name=lambda: 'Jane'); view_same = ReviewSubmissionDelete(); view_same.object = SimpleNamespace(user=user) (+4 thiết lập) | assert str(view_same.action_object_name()) == 'Your review'; assert str(view_none.action_object_name()) == 'Your review' | L757→L759 (Sai) | Pass |
