# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-134` (`TeamSerializer.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/team.py` (dòng 78–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_134_TeamSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-134-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L81→L82 (Đúng); L91→L96 (Đúng) |
| P2 | V2-134-WB-02 | `START → 1 → 3 → EXIT` | L81→L91 (Sai); L91→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-134-WB-01 | P1 | `test_V2_134_C2_both_true` | _stub_deps(monkeypatch); orga = SimpleNamespace(events=SimpleNamespace(all=lambda: 'orga_events')); inst = SimpleNamespace(_state=SimpleNamespace(adding=False), events=SimpleNamespace(all=l… (+1 thiết lập) | assert s.fields['limit_tracks'].child_relation.queryset == 'tracks_qs'; assert s.fields['invites'].child_relation.queryset == 'invites_qs'; assert s.fields['limit_events'].child_relation.queryset == 'inst_events' (+1 as… | L81→L82 (Đúng); L91→L96 (Đúng) | Pass |
| V2-134-WB-02 | P2 | `test_V2_134_C2_both_false` | _stub_deps(monkeypatch); s = TeamSerializer(instance=None, context={}) | assert s.fields['limit_events'].child_relation.queryset == 'init_limit_events'; assert s.fields['limit_tracks'].child_relation.queryset == 'init_limit_tracks'; assert s.fields['invites'].child_relation.queryset == 'init… | L81→L91 (Sai); L91→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_134_TeamSerializer___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_134_TeamSerializer___init.py
from types import SimpleNamespace
from unittest.mock import MagicMock

import pretalx.api.serializers.team as team_module
from pretalx.api.serializers.mixins import PretalxSerializer
from pretalx.api.serializers.team import TeamSerializer


def _stub_deps(monkeypatch):
    def fake_super_init(self, *args, **kwargs):
        self.instance = kwargs.get("instance", None)
        self._fake_fields = {
            name: SimpleNamespace(child_relation=SimpleNamespace(queryset=f"init_{name}"))
            for name in ("limit_events", "limit_tracks", "invites", "members")
        }

    monkeypatch.setattr(PretalxSerializer, "__init__", fake_super_init)
    monkeypatch.setattr(TeamSerializer, "fields", property(lambda self: self._fake_fields))
    monkeypatch.setattr(
        team_module,
        "Track",
        SimpleNamespace(objects=SimpleNamespace(filter=MagicMock(return_value="tracks_qs"))),
    )
    monkeypatch.setattr(
        team_module,
        "TeamInvite",
        SimpleNamespace(objects=SimpleNamespace(filter=MagicMock(return_value="invites_qs"))),
    )


def test_V2_134_C2_both_true(monkeypatch):
    """Phủ nhánh L81->L82 (Đúng) và L91->L96 (Đúng)."""
    _stub_deps(monkeypatch)
    orga = SimpleNamespace(events=SimpleNamespace(all=lambda: "orga_events"))
    inst = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        events=SimpleNamespace(all=lambda: "inst_events"),
        members=SimpleNamespace(all=lambda: "inst_members"),
    )
    s = TeamSerializer(instance=inst, context={"request": SimpleNamespace(organiser=orga)})
    assert s.fields["limit_tracks"].child_relation.queryset == "tracks_qs"
    assert s.fields["invites"].child_relation.queryset == "invites_qs"
    assert s.fields["limit_events"].child_relation.queryset == "inst_events"
    assert s.fields["members"].child_relation.queryset == "inst_members"


def test_V2_134_C2_both_false(monkeypatch):
    """Phủ nhánh L81->L91 (Sai) và L91->thoát hàm (Sai)."""
    _stub_deps(monkeypatch)
    s = TeamSerializer(instance=None, context={})
    assert s.fields["limit_events"].child_relation.queryset == "init_limit_events"
    assert s.fields["limit_tracks"].child_relation.queryset == "init_limit_tracks"
    assert s.fields["invites"].child_relation.queryset == "init_invites"
    assert s.fields["members"].child_relation.queryset == "init_members"
```
