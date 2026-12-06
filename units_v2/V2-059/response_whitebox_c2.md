# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-059` (`render_diff`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 27`, `V(G) = 9`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-059-WB-01 | `START → 1 → 2 → 4 → 6 → 8 → EXIT ; START → 1 → 9 → 10 → 11 → 12 → 10 → 16 → 18 → EXIT ; START → 1 → 9 → 10 → 11 → 13 → 14 → 10 → 16 → 18 → EXIT` | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) |
| P2 | V2-059-WB-02 | `START → 1 → 2 → 3 → EXIT` | L111→L112 (Đúng); L113→L114 (Đúng) |
| P3 | V2-059-WB-03 | `START → 1 → 9 → 10 → 11 → 12 → 10 → 16 → 17 → 18 → EXIT ; START → 1 → 9 → 10 → 11 → 13 → 14 → 10 → 16 → 17 → 18 → EXIT ; START → 1 → 9 → 10 → 11 → 13 → 15 → 10 → 16 → 17 → 18 → EXIT` | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-059-WB-01 | P1 | `test_change_row_localized_dict_diffs` | res_single = change_row(_context(locale='de'), 'title', {'old': 'Hello', 'new': {'en': 'W…; res_multi = change_row(_context(locale='fr'), 'title', {'old': {'en': 'Hi', 'de': 'Hallo'…; langs = {row['language']: row for r… | assert len(res_single['rows']) == 1; assert res_single['rows'][0]['language'] == 'en'; assert res_single['rows'][0]['old'] == 'Hello' (+5 assert) | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) | Pass |
| V2-059-WB-02 | P2 | `test_render_diff_non_diff_without_markdown` | result = diff.render_diff(None, '*new*', markdown=False) | assert result == {'is_diff': False} | L111→L112 (Đúng); L113→L114 (Đúng) | Pass |
| V2-059-WB-03 | P3 | `test_render_diff_markdown_diff_invokes_render_markdown` | result = diff.render_diff('*hello* old', '*hello* new', markdown=True) | assert result['is_diff'] is True; assert result['old_html'].startswith('<rendered>'); assert '<del>old</del>' in result['old_html'] (+2 assert) | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py
# U017 (render_diff) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from django.db import models
from pretalx.common.tables import BooleanColumn
from pretalx.common.templatetags.history import change_row


pytestmark = pytest.mark.unit

def _context(locale="en"):
    event = SimpleNamespace(locale=locale) if locale is not None else None
    return {"request": SimpleNamespace(event=event)}

def _log(content_object=None):
    return SimpleNamespace(content_object=content_object or SimpleNamespace())


def test_change_row_localized_dict_diffs():
    res_single = change_row(
        _context(locale="de"),
        "title",
        {"old": "Hello", "new": {"en": "World"}},
        _log(),
    )
    assert len(res_single["rows"]) == 1
    assert res_single["rows"][0]["language"] == "en"
    assert res_single["rows"][0]["old"] == "Hello"
    assert res_single["rows"][0]["new"] == "World"
    assert res_single["rows"][0]["rowspan"] == 1

    res_multi = change_row(
        _context(locale="fr"),
        "title",
        {"old": {"en": "Hi", "de": "Hallo"}, "new": "Bonjour"},
        _log(),
    )
    langs = {row["language"]: row for row in res_multi["rows"]}
    assert set(langs.keys()) == {"en", "de", "fr"}
    assert langs["fr"]["new"] == "Bonjour"
    assert res_multi["rows"][0]["rowspan"] == 3


import pytest
from pretalx.common.text import diff


pytestmark = pytest.mark.unit


def test_render_diff_non_diff_without_markdown():
    result = diff.render_diff(None, "*new*", markdown=False)

    assert result == {"is_diff": False}


def test_render_diff_markdown_diff_invokes_render_markdown(monkeypatch):
    monkeypatch.setattr(diff, "render_markdown", lambda value: f"<rendered>{value}</rendered>")

    result = diff.render_diff("*hello* old", "*hello* new", markdown=True)

    assert result["is_diff"] is True
    assert result["old_html"].startswith("<rendered>")
    assert "<del>old</del>" in result["old_html"]
    assert result["new_html"].startswith("<rendered>")
    assert "<ins>new</ins>" in result["new_html"]
```
