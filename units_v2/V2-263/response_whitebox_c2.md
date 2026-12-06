# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-263` (`ObjectTypeFilter.get_choices`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/log.py` (dòng 22–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_263_ObjectTypeFilter_get_choices.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-263-WB-01 | `START → 1 → 2 → EXIT` | L23→L24 (Đúng) |
| P2 | V2-263-WB-02 | `START → 1 → 3 → EXIT` | L23→L25 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-263-WB-01 | P1 | `test_V2_263_c2_no_event` | Gọi `test_V2_263_c2_no_event` | assert ObjectTypeFilter.get_choices(SimpleNamespace(event=None)) == [] | L23→L24 (Đúng) | Pass |
| V2-263-WB-02 | P2 | `test_V2_263_c2_with_event` | ev = SimpleNamespace(pk=7); choices = ObjectTypeFilter.get_choices(SimpleNamespace(event=ev)) | assert [(c.value, c.label) for c in choices] == [('1', 'Alpha'), ('2', 'Beta')] | L23→L25 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_263_ObjectTypeFilter_get_choices.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_263_ObjectTypeFilter_get_choices.py
# V2-263 (ObjectTypeFilter.get_choices) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import log as log_module
from pretalx.common.tables.log import ObjectTypeFilter


pytestmark = pytest.mark.unit


def test_V2_263_c2_no_event():
    assert ObjectTypeFilter.get_choices(SimpleNamespace(event=None)) == []


def test_V2_263_c2_with_event(monkeypatch):
    class _FakeActivityQS:
        def values_list(self, field, flat=False):
            assert field == "content_type"
            assert flat is True
            return self

        def distinct(self):
            return [2, 1]

    ev = SimpleNamespace(pk=7)
    monkeypatch.setattr(
        log_module,
        "ActivityLog",
        SimpleNamespace(
            objects=SimpleNamespace(
                filter=lambda event: _FakeActivityQS() if event is ev else None
            )
        ),
    )
    monkeypatch.setattr(
        log_module,
        "ContentType",
        SimpleNamespace(
            objects=SimpleNamespace(
                filter=lambda id__in: [
                    SimpleNamespace(id=2, label="Beta"),
                    SimpleNamespace(id=1, label="Alpha"),
                ]
            )
        ),
    )
    monkeypatch.setattr(log_module, "content_type_label", lambda ct: ct.label)
    monkeypatch.setattr(
        log_module,
        "FilterChoice",
        lambda value, label: SimpleNamespace(value=value, label=label),
    )

    choices = ObjectTypeFilter.get_choices(SimpleNamespace(event=ev))
    assert [(c.value, c.label) for c in choices] == [("1", "Alpha"), ("2", "Beta")]
```
