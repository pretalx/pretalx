# V2-314 · `OutboxMailTable.value_template_role` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 197–200)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_314_OutboxMailTable_value_template_role.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-314-BB-05 | Biên | `len(record.template.role) = 0` (`""`, P1) | `record.template = SimpleNamespace(role="")` | `value_template_role(record)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-314-BB-06 | Cận biên | `len(record.template.role) = 1` (`"a"`, `0 + 1`, P2) | `record.template = SimpleNamespace(role="a")` | `value_template_role(record)` | Trả về `"a"` | Đúng như kết quả mong đợi | Pass |
