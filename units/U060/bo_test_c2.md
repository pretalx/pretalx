# U060 · `AnswerViewSet.perform_create` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/question.py` (dòng 285–323)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U060-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT` | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→L316 (Đúng) |
| P2 | U060-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→thoát hàm (Sai) |
| P3 | U060-WB-03 | `START → 1 → 2 → 8 → 9 → EXIT` | L295→L296 (khớp); L315→L316 (Đúng) |
| P4 | U060-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L295→L297 (không khớp); L297→L299 (không khớp); L299→L300 (khớp); L315→L316 (Đúng) |
| P5 | U060-WB-05 | `START → 1 → 3 → 4 → 8 → 9 → EXIT` | L295→L297 (không khớp); L297→L298 (khớp); L315→L316 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U060-WB-01 | P1 | old_answer='old-str'; new_answer='new-str'; should_log=True | assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": {"question-5": old_answer}, "new_data": {"question-5": new_answer}, }, ) ]; assert log_calls == [] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→L316 (Đúng) | Pass |
| U060-WB-02 | P2 | old_answer='same-str'; new_answer='same-str'; should_log=False | assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": {"question-5": old_answer}, "new_data": {"question-5": new_answer}, }, ) ]; assert log_calls == [] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→thoát hàm (Sai) | Pass |
| U060-WB-03 | P3 | variant=QuestionVariant.CHOICES; data_extra={'options': ['opt-1']} | expected_value='opt-1' ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L296 (khớp); L315→L316 (Đúng) | Pass |
| U060-WB-04 | P4 | variant=QuestionVariant.FILE; data_extra={'answer_file': 'file-obj', 'answer': 'ignored'} | expected_value='file-obj' ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L300 (khớp); L315→L316 (Đúng) | Pass |
| U060-WB-05 | P5 | variant=QuestionVariant.MULTIPLE; data_extra={'options': ['opt-1', 'opt-2']} | expected_value=['opt-1', 'opt-2'] ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L297 (không khớp); L297→L298 (khớp); L315→L316 (Đúng) | Pass |
