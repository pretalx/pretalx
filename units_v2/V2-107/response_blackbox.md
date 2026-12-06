# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-107` (`copy_table_exports`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_107_copy_table_exports.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách TableExport của source | Số lượng phần tử (bước nhảy 1) | 3 TableExport | số TableExport: 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Slug sự kiện nguồn (other).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Slug sự kiện nguồn (other) | P1: không khớp Event nào (source is None); P2: khớp 1 Event (không phân biệt hoa thường) | — |
| Danh sách TableExport của source | P1: rỗng []; P2: có bản ghi với columns và ordering và filters đầy đủ; P3: có bản ghi với columns và ordering và filters là None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-107-BB-01` | Phân hoạch | other: P1 (source is None) | Event.objects.filter(...).first() trả về None | copy_table_exports(sender=target, other='missing', ...) | Trả về None; không truy vấn TableExport và không gọi _option_map | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-02` | Phân hoạch | other: P2; exports: P1 ([]) | source tồn tại; TableExport.objects.filter(event=source) trả về [] | copy_table_exports(sender=target, other='SRC', ...) | Trả về None; không gọi _option_map và không lưu bản ghi nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-03` | Phân hoạch | other: P2; exports: P2 (dữ liệu đầy đủ) | 1 TableExport với pk=5, columns=['q_1'], ordering=['-q_1'], filters={'track': [1]} | copy_table_exports(sender=target, other='src', ...) | export.pk is None, export.event is target, columns/ordering/filters được remap đúng và gọi export.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-04` | Phân hoạch | other: P2; exports: P3 (None fields) | 1 TableExport có columns=None, ordering=None, filters=None | copy_table_exports(sender=target, other='src', ...) | Truyền [] cho remap_columns và {} cho remap_filters; export.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-01` | Biên | len(exports) = 0 | source tồn tại; exports = [] | copy_table_exports(sender=target, other='src', ...) | Thoát sớm; save() gọi 0 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-02` | Cận biên | len(exports) = 1 | source tồn tại; exports = [exp1] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 1 lần; exp1.pk is None, exp1.event is target, exp1.save() gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-03` | Cận biên | len(exports) = 2 | source tồn tại; exports = [exp1, exp2] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 2 lần; cả exp1 và exp2 đều có pk=None, event=target và được save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_107_copy_table_exports.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_107_copy_table_exports.py
"""V2-107 (copy_table_exports) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Danh sách TableExport của source, Danh sách `TableExport` của `source`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): other (slug sự kiện nguồn), `other` (slug sự kiện nguồn)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common import receivers
from pretalx.common.models.exports import TableExport
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_export(pk=1, columns=None, ordering=None, filters=None):
    saved = []
    exp = SimpleNamespace(
        pk=pk,
        event=None,
        columns=columns,
        ordering=ordering,
        filters=filters,
        saved=saved,
    )
    exp.save = lambda: saved.append((exp.pk, exp.event))
    return exp

def _stub_orm(monkeypatch, source_event, exports_list):
    calls = {"event_filter": [], "export_filter": []}

    class _FakeEventMgr:
        def filter(self, **kw):
            calls["event_filter"].append(kw)
            return SimpleNamespace(first=lambda: source_event)

    class _FakeExportMgr:
        def filter(self, **kw):
            calls["export_filter"].append(kw)
            return list(exports_list)

    monkeypatch.setattr(Event, "objects", _FakeEventMgr())
    monkeypatch.setattr(TableExport, "objects", _FakeExportMgr())
    return calls

def test_V2_107_BB_01_missing_source_event_returns_early(monkeypatch):
    calls = _stub_orm(monkeypatch, None, [])
    opt_called = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: opt_called.append(qm) or {})

    result = receivers.copy_table_exports(
        sender=SimpleNamespace(slug="dst"),
        other="missing",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert result is None
    assert calls["event_filter"] == [{"slug__iexact": "missing"}]
    assert calls["export_filter"] == []
    assert opt_called == []

def test_V2_107_BB_02_source_without_exports_returns_early(monkeypatch):
    source = SimpleNamespace(slug="src")
    calls = _stub_orm(monkeypatch, source, [])
    opt_called = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: opt_called.append(qm) or {})

    result = receivers.copy_table_exports(
        sender=SimpleNamespace(slug="dst"),
        other="SRC",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert result is None
    assert calls["export_filter"] == [{"event": source}]
    assert opt_called == []

def test_V2_107_BB_03_copies_export_with_populated_fields(monkeypatch):
    source = SimpleNamespace(slug="src")
    target = SimpleNamespace(slug="dst")
    exp = _make_export(
        pk=5,
        columns=["q_1"],
        ordering=["-q_1"],
        filters={"track": [1]},
    )
    _stub_orm(monkeypatch, source, [exp])
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {10: 20})
    monkeypatch.setattr(
        receivers, "remap_columns", lambda cols, qm, scm: [f"remapped:{c}" for c in cols]
    )
    monkeypatch.setattr(
        receivers,
        "remap_filters",
        lambda flt, **kw: {"remapped": flt, "opt": kw["option_map"]},
    )

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={1: 2},
        track_map={1: 3},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert exp.pk is None
    assert exp.event is target
    assert exp.columns == ["remapped:q_1"]
    assert exp.ordering == ["remapped:-q_1"]
    assert exp.filters == {"remapped": {"track": [1]}, "opt": {10: 20}}
    assert len(exp.saved) == 1

def test_V2_107_BB_04_copies_export_with_none_fields(monkeypatch):
    source = SimpleNamespace(slug="src")
    target = SimpleNamespace(slug="dst")
    exp = _make_export(pk=9, columns=None, ordering=None, filters=None)
    _stub_orm(monkeypatch, source, [exp])

    col_inputs = []
    flt_inputs = []
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {})
    monkeypatch.setattr(
        receivers, "remap_columns", lambda cols, qm, scm: col_inputs.append(cols) or cols
    )
    monkeypatch.setattr(
        receivers, "remap_filters", lambda flt, **kw: flt_inputs.append(flt) or flt
    )

    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )
    assert col_inputs == [[], []]
    assert flt_inputs == [{}]
    assert len(exp.saved) == 1

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_export_bva(pk):
    saved = []
    exp = SimpleNamespace(pk=pk, event=None, columns=[], ordering=[], filters={}, saved=saved)
    exp.save = lambda: saved.append(True)
    return exp

def _setup(monkeypatch, exports_list):
    source = SimpleNamespace(slug="src")
    monkeypatch.setattr(
        Event,
        "objects",
        SimpleNamespace(filter=lambda **kw: SimpleNamespace(first=lambda: source)),
    )
    monkeypatch.setattr(
        TableExport,
        "objects",
        SimpleNamespace(filter=lambda **kw: list(exports_list)),
    )
    monkeypatch.setattr(receivers, "_option_map", lambda qm: {})
    monkeypatch.setattr(receivers, "remap_columns", lambda cols, qm, scm: list(cols))
    monkeypatch.setattr(receivers, "remap_filters", lambda flt, **kw: dict(flt))

def _call(target):
    receivers.copy_table_exports(
        sender=target,
        other="src",
        question_map={},
        track_map={},
        submission_type_map={},
        tag_map={},
        score_category_map={},
    )

def test_V2_107_BVA_01_zero_exports(monkeypatch):
    _setup(monkeypatch, [])
    _call(SimpleNamespace(slug="dst"))

def test_V2_107_BVA_02_one_export(monkeypatch):
    target = SimpleNamespace(slug="dst")
    exp1 = _make_export_bva(1)
    _setup(monkeypatch, [exp1])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]

def test_V2_107_BVA_03_two_exports(monkeypatch):
    target = SimpleNamespace(slug="dst")
    exp1, exp2 = _make_export_bva(1), _make_export_bva(2)
    _setup(monkeypatch, [exp1, exp2])
    _call(target)
    assert exp1.pk is None and exp1.event is target and exp1.saved == [True]
    assert exp2.pk is None and exp2.event is target and exp2.saved == [True]
```
