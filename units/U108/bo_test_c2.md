# U108 · `questions_for_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 53–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U108_questions_for_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U108-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) |
| P2 | U108-WB-02 | `START → 1 → 2 → 12 → 14 → EXIT` | L65→L66 (Đúng); L86→L89 (Sai) |
| P3 | U108-WB-03 | `START → 1 → 3 → 4 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) |
| P4 | U108-WB-04 | `START → 1 → 3 → 5 → 6 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) |
| P5 | U108-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) |
| P6 | U108-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 13 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) |
| P7 | U108-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U108-WB-01 | P1 | is_anonymous=False; perms={'submission.list_question'}; reviewer=False; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-02 | P2 | is_anonymous=False; perms=set(); reviewer=True; can_names=True | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L66 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-03 | P3 | is_anonymous=False; perms=set(); reviewer=True; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-04 | P4 | is_anonymous=False; perms={'submission.update_question'}; reviewer=False; can_names=False | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-05 | P5 | is_anonymous=False; perms={'submission.orga_list_question'}; reviewer=False; can_names=False | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-06 | P6 | is_anonymous=True; perms={'submission.list_question'}; reviewer=False; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) | Pass |
| U108-WB-07 | P7 | Kịch bản dựng trong test: returns none without permissions | assert question_queries.questions_for_user(event, user) == "NONE" | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) | Pass |
