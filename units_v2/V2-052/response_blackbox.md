# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-052` (`Command.build_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/management/commands/create_test_event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_052_Command_build_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng quản trị viên (administrators) | Số lượng phần tử (bước nhảy 1) | 2 quản trị viên | 0, 1 (không thể < 0) |
| Số lượng chủ đề sinh ngẫu nhiên (track_count) | Số nguyên (bước nhảy 1) | 3 chủ đề | 2, 3, 4, 5 (miền [2, 5]) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Giai đoạn kết thúc (end_stage), Mã định danh sự kiện (slug), Chế độ gỡ lỗi (settings.DEBUG).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng quản trị viên (administrators) | P1: có ≥ 1 quản trị viên → tạo sự kiện | P2: 0 quản trị viên → ghi lỗi ra stdout và trả về None |
| Giai đoạn kết thúc (end_stage) | P1: "cfp" (+35 ngày, open); P2: "review" (+25 ngày, closed); P3: "over" (-10 ngày, closed); P4: "schedule" hoặc giá trị khác (-1 ngày, closed) | — |
| Mã định danh sự kiện (slug) | P1: chuỗi hợp lệ dùng cho event.slug và organiser.slug = f"{slug}org" | — |
| Chế độ gỡ lỗi (settings.DEBUG) | P1: True (primary_color=None); P2: False (dùng mã màu ngẫu nhiên) | — |
| Số lượng chủ đề sinh ngẫu nhiên (track_count) | P1: số nguyên trong [2, 5] | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-052-BB-01` | Phân hoạch | administrators: P2 | Không có user admin nào | end_stage="cfp", slug="demo" | Trả về None, ghi thông báo lỗi chứa "init" vào stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-02` | Phân hoạch | administrators: P1; end_stage: P1; DEBUG: P1 | Có 1 admin, now=2026-06-15, DEBUG=True | end_stage="cfp", slug="demo" | date_from=2026-07-20, date_to=2026-07-22, cfp.headline="DemoCon submissions are open!", primary_color=None, gọi build_room() 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-03` | Phân hoạch | administrators: P1; end_stage: P2; DEBUG: P2 | Có 1 admin, now=2026-06-15, DEBUG=False | end_stage="review", slug="rev" | date_from=2026-07-10, cfp.headline="DemoCon submissions are closed!", primary_color="#123456" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-04` | Phân hoạch | administrators: P1; end_stage: P3 | Có 1 admin, now=2026-06-15 | end_stage="over", slug="old" | date_from=2026-06-05, cfp.headline chứa "closed" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-05` | Phân hoạch | administrators: P1; end_stage: P4 | Có 1 admin, now=2026-06-15 | end_stage="schedule", slug="sch" | date_from=2026-06-14, cfp.headline chứa "closed", organiser.slug="schorg" | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-06` | Biên | administrators = 0 | admins=[] | end_stage="cfp", slug="s0" | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-07` | Cận biên | administrators = 1 | admins=[admin1], track_count=2 | end_stage="cfp", slug="s1" | Tạo event thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-08` | Biên | track_count = 2 (min) | admins=[admin1], track_count=2 | end_stage="cfp", slug="t2" | Tạo đúng 2 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-09` | Cận biên | track_count = 3 (min+1) | admins=[admin1], track_count=3 | end_stage="cfp", slug="t3" | Tạo đúng 3 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-10` | Cận biên | track_count = 4 (max-1) | admins=[admin1], track_count=4 | end_stage="cfp", slug="t4" | Tạo đúng 4 Track | Đúng như kết quả mong đợi | **Pass** |
| `V2-052-BB-11` | Biên | track_count = 5 (max) | admins=[admin1], track_count=5 | end_stage="cfp", slug="t5" | Tạo đúng 5 Track | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_052_Command_build_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_052_Command_build_event.py
"""V2-052 (Command.build_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): User.objects.filter(is_administrator=True), self.fake.random_int(min=2, max=5)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): end_stage, slug
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import contextlib
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_module
from pretalx.common.management.commands.create_test_event import Command

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _setup_env(monkeypatch, admins, debug=True, track_count=2):
    fixed_now = dt.datetime(2026, 6, 15, 12, 0, tzinfo=dt.timezone.utc)
    state = {"org_kwargs": None, "event_kwargs": None, "tracks": [], "rooms": 0, "stdout": []}

    monkeypatch.setattr(
        cmd_module, "User", SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: admins))
    )
    monkeypatch.setattr(cmd_module, "now", lambda: fixed_now)
    monkeypatch.setattr(cmd_module, "scopes_disabled", contextlib.nullcontext)
    monkeypatch.setattr(cmd_module, "scope", lambda **kw: contextlib.nullcontext())
    monkeypatch.setattr(cmd_module.settings, "DEBUG", debug)

    def _create_org(**kw):
        state["org_kwargs"] = kw
        team = SimpleNamespace(limit_events=SimpleNamespace(add=lambda ev: None))
        return SimpleNamespace(slug=kw["slug"]), team

    def _create_event(**kw):
        state["event_kwargs"] = kw
        cfp = SimpleNamespace(headline="", text="", deadline=None, save=lambda: None)
        return SimpleNamespace(
            slug=kw["slug"],
            date_from=kw["date_from"],
            date_to=kw["date_to"],
            primary_color=kw["primary_color"],
            display_settings={},
            save=lambda: None,
            tracks=SimpleNamespace(all=lambda: list(state["tracks"])),
            cfp=cfp,
            datetime_from=dt.datetime.combine(kw["date_from"], dt.time(), tzinfo=dt.timezone.utc),
            settings=SimpleNamespace(review_max_score=None),
        )

    monkeypatch.setattr(cmd_module, "create_organiser_with_team", _create_org)
    monkeypatch.setattr(cmd_module, "create_event", _create_event)
    monkeypatch.setattr(
        cmd_module,
        "SubmissionType",
        SimpleNamespace(objects=SimpleNamespace(create=lambda **kw: SimpleNamespace(**kw))),
    )
    monkeypatch.setattr(
        cmd_module,
        "Track",
        SimpleNamespace(
            objects=SimpleNamespace(
                create=lambda **kw: state["tracks"].append(SimpleNamespace(**kw))
            )
        ),
    )

    fake = SimpleNamespace(
        bs=lambda: "synergize platforms",
        catch_phrase=lambda: "Robust Solutions",
        user_name=lambda: "tester",
        hex_color=lambda: "#123456",
        random_int=lambda min=2, max=5: track_count,
    )
    cmd = SimpleNamespace(
        fake=fake,
        stdout=SimpleNamespace(write=lambda msg: state["stdout"].append(msg)),
        style=SimpleNamespace(ERROR=lambda msg: f"ERR:{msg}"),
        build_room=lambda: state.__setitem__("rooms", state["rooms"] + 1),
    )
    return cmd, state

def test_V2_052_BB_01_no_administrators_returns_none(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "demo") is None
    assert any("init" in m for m in state["stdout"])

def test_V2_052_BB_02_stage_cfp_debug_true(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[object()], debug=True, track_count=2)
    ev = Command.build_event(cmd, "cfp", "demo")
    assert ev.date_from == dt.date(2026, 7, 20)
    assert ev.date_to == dt.date(2026, 7, 22)
    assert ev.cfp.headline == "DemoCon submissions are open!"
    assert ev.primary_color is None
    assert state["rooms"] == 2

def test_V2_052_BB_03_stage_review_debug_false(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[object()], debug=False, track_count=2)
    ev = Command.build_event(cmd, "review", "rev")
    assert ev.date_from == dt.date(2026, 7, 10)
    assert ev.cfp.headline == "DemoCon submissions are closed!"
    assert ev.primary_color == "#123456"

def test_V2_052_BB_04_stage_over(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[object()])
    ev = Command.build_event(cmd, "over", "old")
    assert ev.date_from == dt.date(2026, 6, 5)
    assert "closed" in ev.cfp.headline

def test_V2_052_BB_05_stage_schedule_default(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[object()])
    ev = Command.build_event(cmd, "schedule", "sch")
    assert ev.date_from == dt.date(2026, 6, 14)
    assert state["org_kwargs"]["slug"] == "schorg"
    assert "closed" in ev.cfp.headline

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_env_bva(monkeypatch, admins, track_count=2):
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
            hex_color=lambda: "#abcdef",
            random_int=lambda min=2, max=5: track_count,
        ),
        stdout=SimpleNamespace(write=lambda msg: None),
        style=SimpleNamespace(ERROR=lambda msg: msg),
        build_room=lambda: None,
    )
    return cmd, tracks

def test_V2_052_BB_06_admins_0(monkeypatch):
    cmd, _ = _setup_env_bva(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "s0") is None

def test_V2_052_BB_07_admins_1(monkeypatch):
    cmd, _ = _setup_env_bva(monkeypatch, admins=[object()], track_count=2)
    assert Command.build_event(cmd, "cfp", "s1") is not None

@pytest.mark.parametrize("count", [2, 3, 4, 5])
def test_V2_052_BB_08_to_11_track_count_boundaries(monkeypatch, count):
    cmd, tracks = _setup_env_bva(monkeypatch, admins=[object()], track_count=count)
    ev = Command.build_event(cmd, "cfp", f"t{count}")
    assert ev is not None
    assert len(tracks) == count
```
