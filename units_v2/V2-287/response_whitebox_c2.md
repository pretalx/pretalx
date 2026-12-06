# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-287` (`create_organiser_with_team`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/organiser.py` (dòng 13–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_287_create_organiser_with_team.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-287-WB-01 | `START → 1 → 2 → 4 → EXIT` | L24→L26 (thoát vòng lặp) |
| P2 | V2-287-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L24→L25 (lặp); L24→L26 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-287-WB-01 | P1 | `test_c2_loop_zero_iterations` | _stub_deps(monkeypatch); organiser, team = create_organiser_with_team(name='Org', slug='org', users=[]) | assert organiser.slug == 'org'; assert team.added == [] | L24→L26 (thoát vòng lặp) | Pass |
| V2-287-WB-02 | P2 | `test_c2_loop_one_and_two_iterations` | _stub_deps(monkeypatch); u1, u2 = (SimpleNamespace(id=1), SimpleNamespace(id=2)); _, team1 = create_organiser_with_team(name='Org1', slug='org1', users=[u1]) (+1 thiết lập) | assert team1.added == [u1]; assert team2.added == [u1, u2] | L24→L25 (lặp); L24→L26 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_287_create_organiser_with_team.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_287_create_organiser_with_team.py
# V2-287 (create_organiser_with_team) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team

pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    class FakeOrganiser:
        def __init__(self, *, name, slug):
            self.name = name
            self.slug = slug
            self.full_clean = MagicMock()
            self.save = MagicMock()

    def fake_create_team(**kwargs):
        added = []
        return SimpleNamespace(
            kwargs=kwargs,
            added=added,
            members=SimpleNamespace(add=MagicMock(side_effect=added.append)),
        )

    monkeypatch.setattr(org_mod, "Organiser", FakeOrganiser)
    monkeypatch.setattr(
        org_mod, "Team", SimpleNamespace(objects=SimpleNamespace(create=fake_create_team))
    )


def test_c2_loop_zero_iterations(monkeypatch):
    # Phủ nhánh L24→L26 (thoát vòng lặp ngay, 0 lần)
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="Org", slug="org", users=[])

    assert organiser.slug == "org"
    assert team.added == []


def test_c2_loop_one_and_two_iterations(monkeypatch):
    # Phủ nhánh L24→L25 (lặp 1 lần và 2 lần) rồi L24→L26 (thoát vòng lặp)
    _stub_deps(monkeypatch)
    u1, u2 = SimpleNamespace(id=1), SimpleNamespace(id=2)

    _, team1 = create_organiser_with_team(name="Org1", slug="org1", users=[u1])
    assert team1.added == [u1]

    _, team2 = create_organiser_with_team(name="Org2", slug="org2", users=[u1, u2])
    assert team2.added == [u1, u2]
```
