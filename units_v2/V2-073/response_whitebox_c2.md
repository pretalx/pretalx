# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-073` (`get_image_for_model`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/image.py` (dòng 244–264)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_073_get_image_for_model.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-073-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 9 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) |
| P2 | V2-073-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) |
| P3 | V2-073-WB-03 | `START → 1 → 2 → EXIT` | L251→L252 (Đúng) |
| P4 | V2-073-WB-04 | `START → 1 → 3 → 4 → 7 → 9 → EXIT` | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-073-WB-01 | P1 | `test_c2_answer_found` | qs = _patch_model(monkeypatch, 'Answer', SimpleNamespace(answer_file='a.png')) | assert get_image_for_model(model='Answer', pk=2, field='answer_file') == 'a.png'; assert qs.select_related_calls == [('question__event', 'submission', 'speaker', 'review')] | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) | Pass |
| V2-073-WB-02 | P2 | `test_c2_event_not_found` | qs = _patch_model(monkeypatch, 'Event', None) | assert get_image_for_model(model='Event', pk=3, field='logo') is None; assert qs.select_related_calls == [] | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) | Pass |
| V2-073-WB-03 | P3 | `test_c2_unknown_model_returns_none` | Gọi `test_c2_unknown_model_returns_none` | assert get_image_for_model(model='NotAModel', pk=1, field='image') is None | L251→L252 (Đúng) | Pass |
| V2-073-WB-04 | P4 | `test_c2_submission_found` | qs = _patch_model(monkeypatch, 'Submission', SimpleNamespace(image='s.png')) | assert get_image_for_model(model='Submission', pk=1, field='image') == 's.png'; assert qs.select_related_calls == [('event',)] | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_073_get_image_for_model.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_073_get_image_for_model.py
# V2-073 (get_image_for_model) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace

import pytest

from pretalx.common import image as image_mod
from pretalx.common.image import get_image_for_model

pytestmark = pytest.mark.unit


class _FakeQuerySet:
    def __init__(self, instance):
        self._instance = instance
        self.select_related_calls = []

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def first(self):
        return self._instance


def _patch_model(monkeypatch, attr_name, instance):
    monkeypatch.setattr(image_mod, "scopes_disabled", lambda: nullcontext())
    qs = _FakeQuerySet(instance)
    monkeypatch.setattr(
        image_mod,
        attr_name,
        SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: qs)),
    )
    return qs


def test_c2_unknown_model_returns_none():
    # L251->L252 (T)
    assert get_image_for_model(model="NotAModel", pk=1, field="image") is None


def test_c2_submission_found(monkeypatch):
    # L251->L253 (F), L255->L256 (T), L262->L264 (F)
    qs = _patch_model(monkeypatch, "Submission", SimpleNamespace(image="s.png"))
    assert get_image_for_model(model="Submission", pk=1, field="image") == "s.png"
    assert qs.select_related_calls == [("event",)]


def test_c2_answer_found(monkeypatch):
    # L251->L253 (F), L255->L257 (F), L257->L258 (T), L262->L264 (F)
    qs = _patch_model(monkeypatch, "Answer", SimpleNamespace(answer_file="a.png"))
    assert get_image_for_model(model="Answer", pk=2, field="answer_file") == "a.png"
    assert qs.select_related_calls == [
        ("question__event", "submission", "speaker", "review")
    ]


def test_c2_event_not_found(monkeypatch):
    # L251->L253 (F), L255->L257 (F), L257->L261 (F), L262->L263 (T)
    qs = _patch_model(monkeypatch, "Event", None)
    assert get_image_for_model(model="Event", pk=3, field="logo") is None
    assert qs.select_related_calls == []
```
