# V2-355 · `Anonymise.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 899–911)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_355_Anonymise_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.next_unanonymised` | P1: falsy (`None`) → `submit_buttons` có 1 nút (`save`); P2: truthy (có submission tiếp theo) → `submit_buttons` có 2 nút (`save`, `next`) | không có | không có biên số – chỉ phân hoạch |
| `**kwargs` | P1: rỗng `{}`; P2: có cặp key-value chuyển tiếp sang `super().get_context_data(**kwargs)` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-355-BB-01 | `self.next_unanonymised`: P1; `**kwargs`: P1 | `super().get_context_data` được stub trả về `{}` | `self.next_unanonymised=None`, `kwargs={}` | `context["submit_buttons"]` có 1 phần tử: `Button(name="action", value="save")` | Đúng như kết quả mong đợi | Pass |
| V2-355-BB-02 | `self.next_unanonymised`: P2; `**kwargs`: P2 | `super().get_context_data` được stub trả về `dict(kwargs)` | `self.next_unanonymised=SimpleNamespace(pk=7)`, `kwargs={"extra": "val"}` | `context["extra"] == "val"`, `context["submit_buttons"]` có 2 phần tử: `save` và `next` (`color="secondary"`, `label` chứa `"Save and go to next unanonymised"`) | Đúng như kết quả mong đợi | Pass |
