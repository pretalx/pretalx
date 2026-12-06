# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-379` (`annotate_assigned_reviews`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 324–328)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_379_annotate_assigned_reviews.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-379-WB-01 | `START → 1 → 3 → EXIT` | L325→L327 (Sai) |
| P2 | V2-379-WB-02 | `START → 1 → 2 → EXIT` | L325→L326 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-379-WB-01 | P1 | `test_V2_379_C2_L325_false_annotates_exists_subquery` | assigned_qs = object(); annotated_qs = object(); qs = SimpleNamespace(query=SimpleNamespace(annotations={}), annotate=MagicMock(return_val… (+3 thiết lập) | assert result is annotated_qs; user.assigned_reviews.filter.assert_called_once_with(event=event, pk=('OuterRef', 'pk')); qs.annotate.assert_called_once_with(is_assigned=('Exists', ('Subquery', assigned_qs))) | L325→L327 (Sai) | Pass |
| V2-379-WB-02 | P2 | `test_V2_379_C2_L325_true_already_annotated` | qs = SimpleNamespace(query=SimpleNamespace(annotations={'is_assigned': True}), annotate=M…; event = SimpleNamespace(id=1); user = SimpleNamespace(assigned_reviews=SimpleNamespace(filter=MagicMock())) | assert annotate_assigned_reviews(qs, event, user) is qs; user.assigned_reviews.filter.assert_not_called(); qs.annotate.assert_not_called() | L325→L326 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_379_annotate_assigned_reviews.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_379_annotate_assigned_reviews.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import annotate_assigned_reviews


def test_V2_379_C2_L325_true_already_annotated():
    """Phủ nhánh L325->L326 (Đúng): 'is_assigned' đã tồn tại trong queryset.query.annotations."""
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={"is_assigned": True}),
        annotate=MagicMock(),
    )
    event = SimpleNamespace(id=1)
    user = SimpleNamespace(assigned_reviews=SimpleNamespace(filter=MagicMock()))

    assert annotate_assigned_reviews(qs, event, user) is qs
    user.assigned_reviews.filter.assert_not_called()
    qs.annotate.assert_not_called()


def test_V2_379_C2_L325_false_annotates_exists_subquery(monkeypatch):
    """Phủ nhánh L325->L327 (Sai): stub OuterRef/Subquery/Exists và kiểm tra lời gọi annotate."""
    monkeypatch.setattr(sub_queries, "OuterRef", lambda name: ("OuterRef", name))
    monkeypatch.setattr(sub_queries, "Subquery", lambda qs_obj: ("Subquery", qs_obj))
    monkeypatch.setattr(sub_queries, "Exists", lambda sq: ("Exists", sq))

    assigned_qs = object()
    annotated_qs = object()
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )
    event = SimpleNamespace(id=1)
    user = SimpleNamespace(
        assigned_reviews=SimpleNamespace(filter=MagicMock(return_value=assigned_qs))
    )

    result = annotate_assigned_reviews(qs, event, user)
    assert result is annotated_qs
    user.assigned_reviews.filter.assert_called_once_with(
        event=event, pk=("OuterRef", "pk")
    )
    qs.annotate.assert_called_once_with(
        is_assigned=("Exists", ("Subquery", assigned_qs))
    )
```
