# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-291` (`BaseEventExtraLinkFormSet.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 414–418)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_291_BaseEventExtraLinkFormSet___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-291-WB-01 | `START → 1 → 2 → 3 → EXIT` | L416→L417 (Đúng) |
| P2 | V2-291-WB-02 | `START → 1 → 3 → EXIT` | L416→L418 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-291-WB-01 | P1 | `test_V2_291_C2_branch_L416_true_event_truthy` | captured = {}; event = SimpleNamespace(locales=['en']); obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet) (+1 thiết lập) | assert obj.event is event; assert captured['args'] == ('arg1',); assert captured['kwargs'] == {'locales': ['en']} | L416→L417 (Đúng) | Pass |
| V2-291-WB-02 | P2 | `test_V2_291_C2_branch_L416_false_event_falsy` | captured = {}; obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet); BaseEventExtraLinkFormSet.__init__(obj, 'arg1') | assert obj.event is None; assert captured['args'] == ('arg1',); assert captured['kwargs'] == {} | L416→L418 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_291_BaseEventExtraLinkFormSet___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_291_BaseEventExtraLinkFormSet___init.py
"""V2-291 · BaseEventExtraLinkFormSet.__init__ — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace

from i18nfield.forms import I18nFormSetMixin

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet


def test_V2_291_C2_branch_L416_true_event_truthy(monkeypatch):
    """Nhánh C2 #1: L416→L417 (Đúng: self.event truthy -> gán kwargs['locales'])."""
    captured = {}
    monkeypatch.setattr(
        I18nFormSetMixin,
        "__init__",
        lambda self, *args, **kwargs: captured.update({"args": args, "kwargs": kwargs}),
    )
    event = SimpleNamespace(locales=["en"])
    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(obj, "arg1", event=event)

    assert obj.event is event
    assert captured["args"] == ("arg1",)
    assert captured["kwargs"] == {"locales": ["en"]}


def test_V2_291_C2_branch_L416_false_event_falsy(monkeypatch):
    """Nhánh C2 #2: L416→L418 (Sai: self.event None -> bỏ qua gán kwargs['locales'])."""
    captured = {}
    monkeypatch.setattr(
        I18nFormSetMixin,
        "__init__",
        lambda self, *args, **kwargs: captured.update({"args": args, "kwargs": kwargs}),
    )
    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(obj, "arg1")

    assert obj.event is None
    assert captured["args"] == ("arg1",)
    assert captured["kwargs"] == {}
```
