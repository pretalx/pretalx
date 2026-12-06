# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-118` (`LanguageWidgetMixin.optgroups`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 68–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_118_LanguageWidgetMixin_optgroups.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-118-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 8 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 7 → 5 → 8 → EXIT` | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) |
| P2 | V2-118-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 7 → 5 → 8 → EXIT` | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L90 (Đúng) |
| P3 | V2-118-WB-03 | `START → 1 → 2 → 4 → 5 → 6 → 5 → 8 → EXIT` | L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai) |
| P4 | V2-118-WB-04 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 8 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 7 → 5 → 8 → EXIT` | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-118-WB-01 | P1 | `test_c2_only_community_choice` | groups = LanguageWidgetMixin.optgroups(_make_widget([('vi', 'Vietnamese')]), 'locale', []) | assert len(groups) == 1; assert groups[0][0] == 'Community'; assert groups[0][2] == 0 | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) | Pass |
| V2-118-WB-02 | P2 | `test_c2_both_official_and_community` | groups = LanguageWidgetMixin.optgroups(_make_widget([('en', 'English'), ('vi', 'Vietnames… | assert len(groups) == 2; assert groups[0][0] == 'Official' and groups[0][2] == 0; assert groups[1][0] == 'Community' and groups[1][2] == 1 | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L90 (Đúng) | Pass |
| V2-118-WB-03 | P3 | `test_c2_empty_choices` | groups = LanguageWidgetMixin.optgroups(_make_widget([]), 'locale', []) | assert groups == [] | L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai) | Pass |
| V2-118-WB-04 | P4 | `test_c2_only_official_choice` | groups = LanguageWidgetMixin.optgroups(_make_widget([('en', 'English')]), 'locale', ['en'… | assert len(groups) == 1; assert groups[0][0] == 'Official'; assert groups[0][2] == 0 | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_118_LanguageWidgetMixin_optgroups.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_118_LanguageWidgetMixin_optgroups.py
# V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.conf import settings

from pretalx.orga.forms.widgets import LanguageWidgetMixin

pytestmark = pytest.mark.unit


def _make_widget(choices):
    return SimpleNamespace(
        choices=choices,
        official_group_label="Official",
        community_label="Community",
        create_option=lambda name, value, label, selected, index, attrs=None: {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": attrs,
        },
    )


def test_c2_empty_choices():
    """Phủ L71→L84 (vòng lặp 0 lần), L85→L89, L89→L85 (Sai cho cả 2 nhóm), L85→L91."""
    groups = LanguageWidgetMixin.optgroups(_make_widget([]), "locale", [])
    assert groups == []


def test_c2_only_official_choice(monkeypatch):
    """Phủ L71→L72 (lặp 1 lần), L73 official=True, L89→L90 (Đúng cho official) & L89→L85 (Sai cho community)."""
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English")]), "locale", ["en"]
    )
    assert len(groups) == 1
    assert groups[0][0] == "Official"
    assert groups[0][2] == 0


def test_c2_only_community_choice(monkeypatch):
    """Phủ L73 official=False, L89→L85 (Sai cho official) & L89→L90 (Đúng cho community)."""
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"vi": {}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("vi", "Vietnamese")]), "locale", []
    )
    assert len(groups) == 1
    assert groups[0][0] == "Community"
    assert groups[0][2] == 0


def test_c2_both_official_and_community(monkeypatch):
    """Phủ L71 lặp >= 2 lần, cả official và community đều không rỗng (L89→L90 Đúng 2 lần)."""
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English"), ("vi", "Vietnamese")]),
        "locale",
        ["vi"],
        attrs={"id": "f"},
    )
    assert len(groups) == 2
    assert groups[0][0] == "Official" and groups[0][2] == 0
    assert groups[1][0] == "Community" and groups[1][2] == 1
```
