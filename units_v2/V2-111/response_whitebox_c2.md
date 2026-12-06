# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-111` (`Event.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_111_Event_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-111-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L467→L468 (Đúng); L472→L473 (Đúng) |
| P2 | V2-111-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) |
| P3 | V2-111-WB-03 | `START → 1 → 2 → 3 → 5 → EXIT ; START → 1 → 3 → 5 → EXIT` | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-111-WB-01 | P1 | `test_event_clean_rejects_date_from_after_date_to` | ev = _make_event(date_from=date(2025, 5, 5), date_to=date(2025, 5, 1)); ev.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'date_from' in exc_info.value.message_dict | L467→L468 (Đúng); L472→L473 (Đúng) | Pass |
| V2-111-WB-02 | P2 | `test_event_clean_rejects_locale_not_in_locales` | ev = _make_event(date_from=date(2025, 5, 1), date_to=date(2025, 5, 2), locale='fr', local…; ev.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'locale' in exc_info.value.message_dict | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) | Pass |
| V2-111-WB-03 | P3 | `test_event_clean_normalises_slug_and_validates_uniqueness` | calls = []; ev_new = _make_event(slug='MyEvent', adding=True, date_from=date(2025, 5, 1), date_to=dat…; ev_new.clean() (+2 thiết lập) | assert ev_new.slug == 'myevent'; assert calls[0] == ('myevent', None); assert ev_existing.slug == '' (+1 assert) | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_111_Event_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_111_Event_clean.py
# U120 (Event.clean) — Bộ test Hộp trắng (C2)
from datetime import date
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models import event as event_model_module
from pretalx.event.models.event import Event


pytestmark = pytest.mark.unit

def _make_event(*, slug="TestSlug", adding=True, date_from=None, date_to=None, locale="en", locales="en"):
    ev = Event(
        slug=slug,
        date_from=date_from,
        date_to=date_to,
        locale=locale,
        locales=locales,
    )
    ev._state = SimpleNamespace(adding=adding)
    return ev


def test_event_clean_normalises_slug_and_validates_uniqueness(monkeypatch):
    calls = []
    monkeypatch.setattr(
        event_model_module,
        "validate_event_slug_unique",
        lambda slug, exclude_event=None: calls.append((slug, exclude_event)),
    )

    ev_new = _make_event(
        slug="MyEvent",
        adding=True,
        date_from=date(2025, 5, 1),
        date_to=date(2025, 5, 2),
        locale="en",
        locales="en,de",
    )
    ev_new.clean()
    assert ev_new.slug == "myevent"
    assert calls[0] == ("myevent", None)

    ev_existing = _make_event(slug="", adding=False, date_from=None, date_to=None, locale="", locales="")
    ev_existing.clean()
    assert ev_existing.slug == ""
    assert calls[1] == ("", ev_existing)


def test_event_clean_rejects_date_from_after_date_to(monkeypatch):
    monkeypatch.setattr(
        event_model_module, "validate_event_slug_unique", lambda *a, **kw: None
    )
    ev = _make_event(
        date_from=date(2025, 5, 5),
        date_to=date(2025, 5, 1),
    )

    with pytest.raises(ValidationError) as exc_info:
        ev.clean()

    assert "date_from" in exc_info.value.message_dict


def test_event_clean_rejects_locale_not_in_locales(monkeypatch):
    monkeypatch.setattr(
        event_model_module, "validate_event_slug_unique", lambda *a, **kw: None
    )
    ev = _make_event(
        date_from=date(2025, 5, 1),
        date_to=date(2025, 5, 2),
        locale="fr",
        locales="en,de",
    )

    with pytest.raises(ValidationError) as exc_info:
        ev.clean()

    assert "locale" in exc_info.value.message_dict
```
