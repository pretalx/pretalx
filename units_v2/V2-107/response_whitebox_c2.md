# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-107` (`copy_table_exports`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/receivers.py` (dòng 111–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_107_copy_table_exports.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-107-WB-01 | `START → 1 → 2 → EXIT` | L125→L126 (Đúng) |
| P2 | V2-107-WB-02 | `START → 1 → 3 → 4 → EXIT` | L125→L127 (Sai); L128→L129 (Đúng) |
| P3 | V2-107-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 6 → EXIT` | L125→L127 (Sai); L128→L130 (Sai); L131→L132 (lặp); L131→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-107-WB-01 | P1 | `test_c2_source_not_found` | Gọi `test_c2_source_not_found` | assert receivers.copy_table_exports(sender=SimpleNamespace(), other='none', question_map={}, track_map={}, su… | L125→L126 (Đúng) | Pass |
| V2-107-WB-02 | P2 | `test_c2_source_found_but_no_exports` | Gọi `test_c2_source_found_but_no_exports` | assert receivers.copy_table_exports(sender=SimpleNamespace(), other='src', question_map={}, track_map={}, sub… | L125→L127 (Sai); L128→L129 (Đúng) | Pass |
| V2-107-WB-03 | P3 | `test_c2_copies_multiple_exports_full_loop` | target = SimpleNamespace(pk=2); e1, e2 = (_make_export(10), _make_export(11)); receivers.copy_table_exports(sender=target, other='src', question_map={}, track_map={}, s… | assert e1.pk is None and e1.event is target and (e1.saved == [True]); assert e2.pk is None and e2.event is target and (e2.saved == [True]) | L125→L127 (Sai); L128→L130 (Sai); L131→L132 (lặp); L131→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_107_copy_table_exports.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_107_copy_table_exports.py
# V2-107 (copy_table_exports) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event


pytestmark = pytest.mark.unit


def _make_export(pk):
    saved = []
    exp = SimpleNamespace(pk=pk, event=None, columns=["c"], ordering=["o"], filters={"f": 1}, saved=saved)
    exp.save = lambda: saved.append(True)
    return exp


def test_c2_source_not_found(monkeypatch):
    # Phủ L125→L126 (Đúng)
    monkeypatch.setattr(
        Event, "objects", SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: None))
    )
    assert (
        receivers.copy_table_exports(
            sender=SimpleNamespace(),
            other="none",
            question_map={},
            track_map={},
            submission_type_map={},
            tag_map={},
            score_category_map={},
        )
        is None
    )


def test_c2_source_found_but_no_exports(monkeypatch):
    # Phủ L125→L127 (Sai), L128→L129 (Đúng)
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: SimpleNamespace(pk=1))),
    )
    monkeypatch.setattr(TableExport, "objects", SimpleNamespace(filter=lambda **kw: []))
    assert (
        receivers.copy_table_exports(
            sender=SimpleNamespace(),
            other="src",
            question_map={},
            track_map={},
            submission_type_map={},
            tag_map={},
            score_category_map={},
        )
        is None
    )


def test_c2_copies_multiple_exports_full_loop(monkeypatch):
    # Phủ L125→L127 (Sai), L128→L130 (Sai), L131→L132 (lặp 2 lần), L131→thoát hàm
    target = SimpleNamespace(pk=2)
    e1, e2 = _make_export(10), _make_export(11)
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: SimpleNamespace(pk=1))),
    )
    monkeypatch.setattr(TableExport, "objects", SimpleNamespace(filter=lambda **kw: [e1, e2]))
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {"o": 1})
    monkeypatch.setattr(receivers, "remap_columns", lambda cols, qm, scm: cols)
    monkeypatch.setattr(receivers, "remap_filters", lambda flt, **kw: flt)

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert e1.pk is None and e1.event is target and e1.saved == [True]
    assert e2.pk is None and e2.event is target and e2.saved == [True]
```
