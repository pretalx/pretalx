# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-247` (`Command.build_cfp_stage`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-247-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → EXIT` | L207→L208 (Đúng); L207→L214 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-247-WB-01 | P1 | `test_build_cfp_stage_creates_submissions_and_adds_extra_speakers` | cmd = _make_command(monkeypatch); fixed_now = datetime(2025, 5, 15, 12, 0, tzinfo=timezone.utc); talk_type = SimpleNamespace(name='Talk') (+6 thiết lập) | assert len(created_submissions) == 53; assert len(added_speakers) == 5; assert all((sub.submission_time >= fixed_now - timedelta(days=20) for sub in created_submissions)) | L207→L208 (Đúng); L207→L214 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py
# U088 (Command.build_cfp_stage) — Bộ test Hộp trắng (C2)
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_mod


pytestmark = pytest.mark.unit

def _make_command(monkeypatch, *, color_name="DarkBlue", random_digit=3):
    cmd = cmd_mod.Command()
    cmd.event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=datetime(2025, 6, 1, 12, 0, tzinfo=timezone.utc)),
        submission_types=None,
    )
    cmd.fake = SimpleNamespace(
        color_name=lambda: color_name,
        random_digit=lambda: random_digit,
        random_int=lambda min, max: min,
        date_time_between_dates=lambda datetime_start, datetime_end: datetime_start,
    )
    return cmd


def test_build_cfp_stage_creates_submissions_and_adds_extra_speakers(monkeypatch):
    cmd = _make_command(monkeypatch)
    fixed_now = datetime(2025, 5, 15, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(cmd_mod, "now", lambda: fixed_now)

    talk_type = SimpleNamespace(name="Talk")
    workshop_type = SimpleNamespace(name="Workshop")
    cmd.event.submission_types = SimpleNamespace(
        get=lambda name__iexact: talk_type if name__iexact == "talk" else workshop_type
    )

    speaker_counter = 0

    def fake_build_speaker():
        nonlocal speaker_counter
        speaker_counter += 1
        return SimpleNamespace(id=speaker_counter)

    added_speakers = []
    created_submissions = []

    def fake_build_submission(speaker, submission_type, submission_time):
        sub = SimpleNamespace(
            speaker=speaker,
            submission_type=submission_type,
            submission_time=submission_time,
            speakers=SimpleNamespace(add=lambda spk: added_speakers.append((sub, spk))),
        )
        created_submissions.append(sub)
        return sub

    monkeypatch.setattr(cmd, "build_speaker", fake_build_speaker)
    monkeypatch.setattr(cmd, "build_submission", fake_build_submission)
    monkeypatch.setattr(cmd_mod.random, "shuffle", lambda seq: None)
    monkeypatch.setattr(cmd_mod.random, "choice", lambda seq: seq[0])

    cmd.build_cfp_stage()

    # min talk (40) + min workshop (13) = 53 submissions
    assert len(created_submissions) == 53
    # min extra speaker assignments = 5
    assert len(added_speakers) == 5
    # Verify submission times are within expected delta
    assert all(
        sub.submission_time >= fixed_now - timedelta(days=20)
        for sub in created_submissions
    )
```
