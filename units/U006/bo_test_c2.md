# U006 · `ReviewTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 606–709)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U006_ReviewTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 30`, `E = 41`, `V(G) = 14`, `C2 = 26/26 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U006-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → 14 → 16 → 18 → 19 → 18 → 22 → 19 → 21 → 23 → 24 → 23 → 25 → 26 → 25 → 27 → EXIT` | L622→L626 (Sai); L626→L628 (Sai); L628→L633 (Sai); L633→L637 (Sai); L637→L643 (Sai); L643→L649 (Sai); L657→L670 (thoát vòng lặp); L670→L687 (Sai); L690→L691 (Đúng); L690→L696 (Sai); L691→L694 (Sai); L698→L699 (Đúng); L698→L701 (Sai); L701→L702 (Đúng); L701→L704 (Sai); L704→thoát hàm (Sai) |
| P2 | U006-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → 15 → 14 → 16 → 17 → 18 → 19 → 20 → 23 → 25 → 27 → 28 → EXIT` | L622→L623 (Đúng); L626→L627 (Đúng); L628→L629 (Đúng); L633→L634 (Đúng); L637→L638 (Đúng); L643→L644 (Đúng); L657→L658 (lặp); L657→L670 (thoát vòng lặp); L670→L671 (Đúng); L690→L691 (Đúng); L691→L692 (Đúng); L698→L701 (Sai); L701→L704 (Sai); L704→L709 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U006-WB-01 | P1 | Kịch bản dựng trong test: review table init explicit flags and tags exclude branches | assert table_mean.request_user is request_user; assert "median_score" in table_mean.exclude; assert "tags" not in table_mean.exclude; … (+2 assert) | L622→L626 (Sai); L626→L628 (Sai); L628→L633 (Sai); L633→L637 (Sai); L637→L643 (Sai); L643→L649 (Sai); L657→L670 (thoát vòng lặp); L670→L687 (Sai); L690→L691 (Đúng); L690→L696 (Sai); L691→L694 (Sai); L698→L699 (Đúng); L698→L701 (Sai); L701→L702 (Đúng); L701→L704 (Sai); L704→thoát hàm (Sai) | Pass |
| U006-WB-02 | P2 | Kịch bản dựng trong test: review table init resolves from event and user | assert table.aggregate_method == "median"; assert table.can_see_all_reviews is True; assert table.is_reviewer is True; … (+10 assert) | L622→L623 (Đúng); L626→L627 (Đúng); L628→L629 (Đúng); L633→L634 (Đúng); L637→L638 (Đúng); L643→L644 (Đúng); L657→L658 (lặp); L657→L670 (thoát vòng lặp); L670→L671 (Đúng); L690→L691 (Đúng); L691→L692 (Đúng); L698→L701 (Sai); L701→L704 (Sai); L704→L709 (Đúng) | Pass |
