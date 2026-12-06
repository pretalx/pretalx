# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-012` (`talk_card`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 41–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 28`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-012-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 7 → 9 → 15 → 17 → 18 → 17 → EXIT` | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P2 | V2-012-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 12 → 14 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P3 | V2-012-WB-03 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 9 → 10 → 11 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P4 | V2-012-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 12 → 13 → 14 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P5 | V2-012-WB-05 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 9 → 15 → 16 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-012-WB-01 | P1 | `test_talk_card_without_submission` | talk = SimpleNamespace(submission=None, description='Coffee break', duration=10, pk=1); lines = list(ascii_schedule.talk_card(talk, col_width=12)) | assert any(('Coffee' in line for line in lines)); assert ' ' * 12 in lines | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-02 | P2 | `test_talk_card_truncates_title_and_speaker` | talk = _talk(title='One two three four five six seven eight nine ten', speaker_names='A v…; lines = list(ascii_schedule.talk_card(talk, col_width=12)) | assert any(('…' in line for line in lines)); assert any(('en' in line for line in lines)); assert lines[0] == ' ' * 12 | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-03 | P3 | `test_talk_card_joins_speaker_and_locale_when_card_is_short` | talk = _talk(speaker_names='Alexandria', duration=20); lines = list(ascii_schedule.talk_card(talk, col_width=12)) | assert any(('Ale…' in line for line in lines)); assert any(('en' in line for line in lines)) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-04 | P4 | `test_talk_card_adds_spacing_on_tall_card_with_speaker` | talk = _talk(speaker_names='Speaker', duration=60); lines = list(ascii_schedule.talk_card(talk, col_width=12)) | assert lines.count(' ' * 12) >= 2; assert any(('Speaker' in line for line in lines)) | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-05 | P5 | `test_talk_card_without_speaker_still_shows_locale` | talk = _talk(speaker_names='', duration=20); lines = list(ascii_schedule.talk_card(talk, col_width=12)) | assert any(('en' in line for line in lines)) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py
# U039 (talk_card) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace
import pytest
from pretalx.agenda.views import ascii as ascii_schedule
from pretalx.common.text.console import UD, get_separator


pytestmark = pytest.mark.unit

def _talk(*, title="Talk", speaker_names="", locale="en", duration=20, pk=1):
    submission = SimpleNamespace(
        title=title,
        display_speaker_names=speaker_names,
        content_locale=locale,
    )
    return SimpleNamespace(
        submission=submission,
        description="Break",
        duration=duration,
        pk=pk,
    )


def test_talk_card_without_submission():
    talk = SimpleNamespace(
        submission=None, description="Coffee break", duration=10, pk=1
    )

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("Coffee" in line for line in lines)
    assert " " * 12 in lines


def test_talk_card_truncates_title_and_speaker():
    talk = _talk(
        title="One two three four five six seven eight nine ten",
        speaker_names="A very long speaker name",
        duration=60,
    )

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("…" in line for line in lines)
    assert any("en" in line for line in lines)
    assert lines[0] == " " * 12


def test_talk_card_joins_speaker_and_locale_when_card_is_short():
    talk = _talk(speaker_names="Alexandria", duration=20)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("Ale\u2026" in line for line in lines)
    assert any("en" in line for line in lines)


def test_talk_card_adds_spacing_on_tall_card_with_speaker():
    talk = _talk(speaker_names="Speaker", duration=60)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert lines.count(" " * 12) >= 2
    assert any("Speaker" in line for line in lines)


def test_talk_card_without_speaker_still_shows_locale():
    talk = _talk(speaker_names="", duration=20)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("en" in line for line in lines)
```
