# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-052` (`Command.build_event`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 54–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 19`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-052-WB-01 | `START → 1 → 2 → EXIT` | L56→L57 (Đúng) |
| P2 | V2-052-WB-02 | `START → 1 → 3 → 4 → 10 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L68 (khớp); L106→L112 (thoát vòng lặp) |
| P3 | V2-052-WB-03 | `START → 1 → 3 → 5 → 6 → 10 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L70 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |
| P4 | V2-052-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L72 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |
| P5 | V2-052-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L73 (không khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-052-WB-01 | P1 | `test_c2_no_admins_branch` | cmd, _ = _setup_c2(monkeypatch, admins=[]) | assert Command.build_event(cmd, 'cfp', 's') is None | L56→L57 (Đúng) | Pass |
| V2-052-WB-02 | P2 | `test_c2_all_stages_and_track_loops[cfp-expected_date0-0]` | Tham số (stage, expected_date, track_count) = ('cfp', dt.date(2026, 7, 20), 0); cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count); ev = Command.build_event(cmd, stage, 'demo') | assert ev.date_from == expected_date; assert len(tracks) == track_count | L56→L63 (Sai); L67→L68 (khớp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-03 | P3 | `test_c2_all_stages_and_track_loops[review-expected_date1-1]` | Tham số (stage, expected_date, track_count) = ('review', dt.date(2026, 7, 10), 1); cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count); ev = Command.build_event(cmd, stage, 'demo') | assert ev.date_from == expected_date; assert len(tracks) == track_count | L56→L63 (Sai); L67→L69 (không khớp); L69→L70 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-04 | P4 | `test_c2_all_stages_and_track_loops[over-expected_date2-2]` | Tham số (stage, expected_date, track_count) = ('over', dt.date(2026, 6, 5), 2); cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count); ev = Command.build_event(cmd, stage, 'demo') | assert ev.date_from == expected_date; assert len(tracks) == track_count | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L72 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-05 | P5 | `test_c2_all_stages_and_track_loops[schedule-expected_date3-2]` | Tham số (stage, expected_date, track_count) = ('schedule', dt.date(2026, 6, 14), 2); cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count); ev = Command.build_event(cmd, stage, 'demo') | assert ev.date_from == expected_date; assert len(tracks) == track_count | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L73 (không khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py
# V2-052 (Command.build_event) — Bộ test Hộp trắng (C2)
import contextlib
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_module
from pretalx.common.management.commands.create_test_event import Command

pytestmark = pytest.mark.unit


def _setup_c2(monkeypatch, admins, track_count=2):
    fixed_now = dt.datetime(2026, 6, 15, 12, 0, tzinfo=dt.timezone.utc)
    tracks = []
    monkeypatch.setattr(
        cmd_module, "User", SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: admins))
    )
    monkeypatch.setattr(cmd_module, "now", lambda: fixed_now)
    monkeypatch.setattr(cmd_module, "scopes_disabled", contextlib.nullcontext)
    monkeypatch.setattr(cmd_module, "scope", lambda **kw: contextlib.nullcontext())
    monkeypatch.setattr(
        cmd_module,
        "create_organiser_with_team",
        lambda **kw: (
            SimpleNamespace(slug=kw["slug"]),
            SimpleNamespace(limit_events=SimpleNamespace(add=lambda e: None)),
        ),
    )
    monkeypatch.setattr(
        cmd_module,
        "create_event",
        lambda **kw: SimpleNamespace(
            slug=kw["slug"],
            date_from=kw["date_from"],
            display_settings={},
            save=lambda: None,
            tracks=SimpleNamespace(all=lambda: list(tracks)),
            cfp=SimpleNamespace(headline="", text="", deadline=None, save=lambda: None),
            datetime_from=dt.datetime.combine(kw["date_from"], dt.time(), tzinfo=dt.timezone.utc),
            settings=SimpleNamespace(review_max_score=None),
        ),
    )
    monkeypatch.setattr(
        cmd_module,
        "SubmissionType",
        SimpleNamespace(objects=SimpleNamespace(create=lambda **kw: None)),
    )
    monkeypatch.setattr(
        cmd_module,
        "Track",
        SimpleNamespace(
            objects=SimpleNamespace(create=lambda **kw: tracks.append(SimpleNamespace(**kw)))
        ),
    )
    cmd = SimpleNamespace(
        fake=SimpleNamespace(
            bs=lambda: "bs",
            catch_phrase=lambda: "Catch Phrase",
            user_name=lambda: "user",
            hex_color=lambda: "#112233",
            random_int=lambda min=2, max=5: track_count,
        ),
        stdout=SimpleNamespace(write=lambda msg: None),
        style=SimpleNamespace(ERROR=lambda msg: msg),
        build_room=lambda: None,
    )
    return cmd, tracks


def test_c2_no_admins_branch(monkeypatch):
    # L56->L57 (True)
    cmd, _ = _setup_c2(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "s") is None


@pytest.mark.parametrize(
    ("stage", "expected_date", "track_count"),
    [
        ("cfp", dt.date(2026, 7, 20), 0),       # L56->L63, L67->L68, L106->L112 (0 iter)
        ("review", dt.date(2026, 7, 10), 1),    # L67->L69, L69->L70, L106->L107 (1 iter)
        ("over", dt.date(2026, 6, 5), 2),       # L69->L71, L71->L72, L106->L107 (2 iters)
        ("schedule", dt.date(2026, 6, 14), 2),  # L71->L73 (default case)
    ],
)
def test_c2_all_stages_and_track_loops(monkeypatch, stage, expected_date, track_count):
    cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count)
    ev = Command.build_event(cmd, stage, "demo")
    assert ev.date_from == expected_date
    assert len(tracks) == track_count
```
