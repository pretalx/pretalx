# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-001` (`copy_event_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/event.py` (dòng 154–336)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_001_copy_event_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 59`, `E = 81`, `V(G) = 24`, `C2 = 40/40 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-001-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → 9 → 10 → 9 → 11 → 12 → 13 → 12 → 15 → 16 → 17 → 16 → 18 → 19 → 18 → 20 → 21 → 22 → 21 → 23 → 24 → 25 → 26 → 24 → 28 → 29 → 30 → 31 → 32 → 31 → 33 → 29 → 34 → 35 → 36 → 35 → 37 → 38 → 39 → 40 → 41 → 42 → 43 → 38 → 44 → 45 → 46 → 47 → 48 → 47 → 49 → 45 → 50 → 51 → 52 → 50 → 54 → 55 → 56 → 55 → 57 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 8 → 9 → 11 → 12 → 13 → 14 → 12 → 15 → 16 → 17 → 16 → 18 → 19 → 18 → 20 → 21 → 22 → 21 → 23 → 24 → 25 → 26 → 27 → 26 → 24 → 28 → 29 → 30 → 31 → 32 → 31 → 33 → 29 → 34 → 35 → 36 → 35 → 37 → 38 → 39 → 41 → 43 → 38 → 44 → 45 → 46 → 47 → 48 → 47 → 49 → 45 → 50 → 51 → 53 → 50 → 54 → 55 → 56 → 55 → 57 → EXIT` | L178→L179 (Đúng); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L187 (lặp); L186→L191 (thoát vòng lặp); L192→L193 (lặp); L192→L200 (thoát vòng lặp); L202→L203 (lặp); L202→L215 (thoát vòng lặp); L209→L202 (Sai); L209→L210 (Đúng); L216→L217 (lặp); L216→L223 (thoát vòng lặp); L223→L224 (lặp); L223→L228 (thoát vòng lặp); L229→L230 (lặp); L229→L236 (thoát vòng lặp); L236→L239 (Đúng); L239→L240 (lặp); L239→L253 (thoát vòng lặp); L244→L239 (thoát vòng lặp); L244→L245 (lặp); L254→L255 (lặp); L254→L270 (thoát vòng lặp); L264→L265 (lặp); L264→L268 (thoát vòng lặp); L271→L272 (lặp); L271→L282 (thoát vòng lặp); L285→L286 (lặp); L285→L295 (thoát vòng lặp); L289→L290 (Đúng); L289→L291 (Sai); L291→L292 (Đúng); L291→L293 (Sai); L306→L307 (lặp); L306→L310 (thoát vòng lặp); L320→L321 (lặp); L320→L325 (thoát vòng lặp) |
| P2 | V2-001-WB-02 | `START → 1 → 3 → 4 → 3 → 5 → 6 → 8 → 9 → 11 → 12 → 15 → 16 → 18 → 20 → 21 → 23 → 28 → 29 → 34 → 35 → 37 → 38 → 44 → 45 → 50 → 54 → 55 → 57 → EXIT` | L178→L182 (Sai); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L191 (thoát vòng lặp); L192→L200 (thoát vòng lặp); L202→L215 (thoát vòng lặp); L216→L223 (thoát vòng lặp); L223→L228 (thoát vòng lặp); L229→L236 (thoát vòng lặp); L236→L253 (Sai); L254→L270 (thoát vòng lặp); L271→L282 (thoát vòng lặp); L285→L295 (thoát vòng lặp); L320→L325 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-001-WB-01 | P1 | `test_copy_event_data_copies_all_relations_and_skips_attributes` | signal_calls = []; init_calls = []; src_default_type = _make_record(pk=10) (+23 thiết lập) | assert target.locale == 'de'; assert target.primary_color == '#111111'; assert target_cfp.default_type is src_default_type (+13 assert) | L178→L179 (Đúng); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L187 (lặp); L186→L191 (thoát vòng lặp); L192→L193 (lặp); L192→L200 (thoát vòng lặp); L202→L203 (lặp); L202→L215 (thoát vòng lặp); L209→L202 (Sai); L209→L210 (Đúng); L216→L217 (lặp); L216→L223 (thoát vòng lặp); L223→L224 (lặp); L223→L228 (thoát vòng lặp); L229→L230 (lặp); L229→L236 (thoát vòng lặp); L236→L239 (Đúng); L239→L240 (lặp); L239→L253 (thoát vòng lặp); L244→L239 (thoát vòng lặp); L244→L245 (lặp); L254→L255 (lặp); L254→L270 (thoát vòng lặp); L264→L265 (lặp); L264→L268 (thoát vòng lặp); L271→L272 (lặp); L271→L282 (thoát vòng lặp); L285→L286 (lặp); L285→L295 (thoát vòng lặp); L289→L290 (Đúng); L289→L291 (Sai); L291→L292 (Đúng); L291→L293 (Sai); L306→L307 (lặp); L306→L310 (thoát vòng lặp); L320→L321 (lặp); L320→L325 (thoát vòng lặp) | Pass |
| V2-001-WB-02 | P2 | `test_copy_event_data_without_skip_attributes_and_with_existing_rooms` | room = _make_record(pk=1); source = SimpleNamespace(slug='src', date_from=dt.date(2025, 1, 1), locale='en', locales=…; target = _make_record(date_from=dt.date(2025, 1, 1), mail_templates=_DummyQS(), submissio… (+1 thiết… | assert target.locale == 'en'; assert room.saved == [] | L178→L182 (Sai); L182→L183 (lặp); L182→L184 (thoát vòng lặp); L186→L191 (thoát vòng lặp); L192→L200 (thoát vòng lặp); L202→L215 (thoát vòng lặp); L216→L223 (thoát vòng lặp); L223→L228 (thoát vòng lặp); L229→L236 (thoát vòng lặp); L236→L253 (Sai); L254→L270 (thoát vòng lặp); L271→L282 (thoát vòng lặp); L285→L295 (thoát vòng lặp); L320→L325 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_001_copy_event_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_001_copy_event_data.py
# U002 (copy_event_data) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.event.domain import event as event_domain


pytestmark = pytest.mark.unit

class _DummyQS:
    def __init__(self, items=(), exists_value=False, values=()):
        self._items = list(items)
        self._exists_value = exists_value
        self._values = list(values)
        self.filter_calls = []
        self.exclude_calls = []
        self.update_calls = []
        self.deleted = False

    def all(self):
        return self

    def __iter__(self):
        return iter(self._items)

    def visible(self):
        return list(self._items)

    def filter(self, *args, **kwargs):
        self.filter_calls.append((args, kwargs))
        return self

    def exclude(self, *args, **kwargs):
        self.exclude_calls.append((args, kwargs))
        return self

    def exists(self):
        return self._exists_value

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def update(self, **kwargs):
        self.update_calls.append(kwargs)
        return 1

    def delete(self):
        self.deleted = True

class _DummyM2M:
    def __init__(self, values=()):
        self._values = list(values)
        self.added = []
        self.set_calls = []

    def add(self, *items):
        self.added.extend(items)

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def set(self, items):
        self.set_calls.append(list(items))

def _make_record(**kwargs):
    saved = []
    deleted = []
    rec = SimpleNamespace(**kwargs)
    rec.saved = saved
    rec.deleted = deleted
    rec.save = lambda *a, **kw: saved.append((a, kw))
    rec.delete = lambda *a, **kw: deleted.append((a, kw))
    return rec


def test_copy_event_data_copies_all_relations_and_skips_attributes(monkeypatch):
    signal_calls = []
    init_calls = []
    monkeypatch.setattr(
        event_domain, "event_copy_data", SimpleNamespace(send=lambda **kw: signal_calls.append(kw))
    )
    monkeypatch.setattr(event_domain, "initialise_event", lambda ev: init_calls.append(ev))

    src_default_type = _make_record(pk=10)
    src_other_type = _make_record(pk=11)
    target_old_default = _make_record(pk=99)

    src_track = _make_record(pk=20)
    src_tag = _make_record(pk=30)
    src_avail = _make_record(
        pk=40,
        start=dt.datetime(2025, 1, 1, 9, 0),
        end=dt.datetime(2025, 1, 1, 17, 0),
    )
    src_room = _make_record(pk=41, availabilities=_DummyQS([src_avail]))
    src_opt = _make_record(pk=50)
    src_question = _make_record(
        pk=51,
        options=_DummyQS([src_opt]),
        tracks=_DummyM2M([20]),
        submission_types=_DummyM2M([10]),
    )
    src_info = _make_record(
        pk=60,
        limit_tracks=_DummyM2M([20]),
        limit_types=_DummyM2M([10]),
    )
    src_rp_with_dates = _make_record(
        pk=70,
        is_active=True,
        start=dt.datetime(2025, 1, 1, 8, 0),
        end=dt.datetime(2025, 1, 2, 8, 0),
    )
    src_rp_without_dates = _make_record(pk=71, is_active=True, start=None, end=None)
    src_score = _make_record(pk=80)
    src_score_cat = _make_record(
        pk=81,
        scores=_DummyQS([src_score]),
        limit_tracks=_DummyM2M([20]),
    )
    src_file_sett = _make_record(pk=90, value="file://logo.png")
    src_text_sett = _make_record(pk=91, value="plain")
    src_pref = _make_record(pk=92)

    flushed = []
    cfp_copied = []

    source = SimpleNamespace(
        slug="src",
        date_from=dt.date(2025, 1, 1),
        locale="en",
        locales="en",
        primary_color="#111111",
        timezone="UTC",
        email="src@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="en",
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_DummyQS([_make_record(pk=1)]),
        mail_templates=_DummyQS([_make_record(pk=2)]),
        submission_types=_DummyQS([src_default_type, src_other_type]),
        cfp=SimpleNamespace(default_type=src_default_type),
        tracks=_DummyQS([src_track]),
        tags=_DummyQS([src_tag]),
        rooms=_DummyQS([src_room]),
        questions=_DummyQS([src_question]),
        information=_DummyQS([src_info]),
        review_phases=_DummyQS([src_rp_with_dates, src_rp_without_dates]),
        score_categories=_DummyQS([src_score_cat]),
        settings=SimpleNamespace(_objects=_DummyQS([src_file_sett, src_text_sett])),
        user_preferences=_DummyQS([src_pref]),
    )

    target_cfp = _make_record(
        default_type=target_old_default,
        default_type_id=target_old_default.pk,
        copy_data_from=lambda src_cfp, skip_attributes=None: cfp_copied.append(
            (src_cfp, skip_attributes)
        ),
    )
    target = _make_record(
        date_from=dt.date(2025, 1, 3),
        locale="de",
        locales="de",
        primary_color="#000000",
        timezone="UTC",
        email="",
        plugins="",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="de",
        landing_page_text="",
        featured_sessions_text="",
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=target_cfp,
        rooms=_DummyQS(exists_value=False),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(flush=lambda: flushed.append(True)),
    )
    team = SimpleNamespace(
        limit_events=_DummyM2M(),
        limit_tracks=_DummyM2M([20, 999]),
    )

    event_domain.copy_event_data(
        target,
        source,
        skip_attributes=["locale"],
        teams=[team],
    )

    assert target.locale == "de"
    assert target.primary_color == "#111111"
    assert target_cfp.default_type is src_default_type
    assert len(target_old_default.deleted) == 1
    assert team.limit_events.added == [target]
    assert team.limit_tracks.added == [src_track]
    assert src_avail.start == dt.datetime(2025, 1, 3, 9, 0)
    assert src_rp_with_dates.is_active is False
    assert src_rp_with_dates.start == dt.datetime(2025, 1, 3, 8, 0)
    assert src_rp_without_dates.start is None
    assert src_file_sett.saved == []
    assert len(src_text_sett.saved) == 1
    assert flushed == [True]
    assert cfp_copied == [(source.cfp, ["locale"])]
    assert len(signal_calls) == 1
    assert init_calls == [target]


def test_copy_event_data_without_skip_attributes_and_with_existing_rooms(monkeypatch):
    monkeypatch.setattr(
        event_domain, "event_copy_data", SimpleNamespace(send=lambda **kw: None)
    )
    monkeypatch.setattr(event_domain, "initialise_event", lambda ev: None)

    room = _make_record(pk=1)
    source = SimpleNamespace(
        slug="src",
        date_from=dt.date(2025, 1, 1),
        locale="en",
        locales="en",
        primary_color="#111111",
        timezone="UTC",
        email="src@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="en",
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_DummyQS(),
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=SimpleNamespace(default_type=None),
        tracks=_DummyQS(),
        tags=_DummyQS(),
        rooms=_DummyQS([room]),
        questions=_DummyQS(),
        information=_DummyQS(),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(_objects=_DummyQS()),
        user_preferences=_DummyQS(),
    )
    target = _make_record(
        date_from=dt.date(2025, 1, 1),
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=SimpleNamespace(default_type_id=1, copy_data_from=lambda *a, **kw: None),
        rooms=_DummyQS(exists_value=True),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(flush=lambda: None),
    )

    event_domain.copy_event_data(target, source)

    assert target.locale == "en"
    assert room.saved == []
```
