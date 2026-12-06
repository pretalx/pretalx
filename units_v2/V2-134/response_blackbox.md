# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-134` (`TeamSerializer.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_134_TeamSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['context']['request'] | P1: có request có thuộc tính organiser; P2: không có context/request hoặc request không có organiser | Không áp dụng |
| Self.instance | P1: đối tượng đơn đã lưu (_state.adding == False); P2: None; P3: list (many); P4: đối tượng đơn chưa lưu (_state.adding == True) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-134-BB-01` | Phân hoạch | request: P2 (không có context); self.instance: P2 (None) | Các child_relation.queryset mang giá trị mặc định ban đầu | TeamSerializer() | Tất cả queryset giữ nguyên giá trị mặc định, không gọi Track.objects.filter hay TeamInvite.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-02` | Phân hoạch | request: P1 (có organiser); self.instance: P2 (None) | request.organiser tồn tại | TeamSerializer(context={'request': request}) | limit_events, limit_tracks, invites được gán queryset theo request.organiser; members giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-03` | Phân hoạch | request: P2 (request không có organiser); self.instance: P1 (đã lưu) | instance._state.adding = False | TeamSerializer(instance=inst, context={'request': req_no_orga}) | limit_events = inst.events.all(), members = inst.members.all(); limit_tracks và invites giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-04` | Phân hoạch | request: P1 (có organiser); self.instance: P1 (đã lưu) | Cả request.organiser và instance đã lưu cùng tồn tại | TeamSerializer(instance=inst, context={'request': request}) | limit_tracks & invites theo organiser; limit_events bị ghi đè thành inst.events.all(); members = inst.members.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-05` | Phân hoạch | request: P2; self.instance: P3 (list) | instance = [team1, team2] | TeamSerializer(instance=[team1, team2]) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-06` | Phân hoạch | request: P2; self.instance: P4 (_state.adding=True) | instance._state.adding = True | TeamSerializer(instance=unsaved_team) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_134_TeamSerializer___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_134_TeamSerializer___init.py
"""V2-134 (TeamSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs['context']['request'], self.instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.api.serializers.team as team_module

from pretalx.api.serializers.mixins import PretalxSerializer

from pretalx.api.serializers.team import TeamSerializer

def _make_fields():
    return {
        name: SimpleNamespace(child_relation=SimpleNamespace(queryset=f"default_{name}"))
        for name in ("limit_events", "limit_tracks", "invites", "members")
    }

def _stub_deps(monkeypatch):
    def fake_super_init(self, *args, **kwargs):
        self.instance = kwargs.get("instance", args[0] if args else None)
        self._fake_fields = _make_fields()

    monkeypatch.setattr(PretalxSerializer, "__init__", fake_super_init)
    monkeypatch.setattr(TeamSerializer, "fields", property(lambda self: self._fake_fields))

    track_filter = MagicMock(return_value="qs_tracks")
    invite_filter = MagicMock(return_value="qs_invites")
    monkeypatch.setattr(
        team_module, "Track", SimpleNamespace(objects=SimpleNamespace(filter=track_filter))
    )
    monkeypatch.setattr(
        team_module, "TeamInvite", SimpleNamespace(objects=SimpleNamespace(filter=invite_filter))
    )
    return track_filter, invite_filter

def test_V2_134_BB_01_no_context_no_instance(monkeypatch):
    track_filter, invite_filter = _stub_deps(monkeypatch)
    s = TeamSerializer()
    assert s.fields["limit_events"].child_relation.queryset == "default_limit_events"
    assert s.fields["limit_tracks"].child_relation.queryset == "default_limit_tracks"
    assert s.fields["invites"].child_relation.queryset == "default_invites"
    assert s.fields["members"].child_relation.queryset == "default_members"
    track_filter.assert_not_called()
    invite_filter.assert_not_called()

def test_V2_134_BB_02_request_with_organiser_no_instance(monkeypatch):
    track_filter, invite_filter = _stub_deps(monkeypatch)
    orga = SimpleNamespace(events=SimpleNamespace(all=lambda: "qs_orga_events"))
    req = SimpleNamespace(organiser=orga)
    s = TeamSerializer(context={"request": req})
    assert s.fields["limit_events"].child_relation.queryset == "qs_orga_events"
    assert s.fields["limit_tracks"].child_relation.queryset == "qs_tracks"
    assert s.fields["invites"].child_relation.queryset == "qs_invites"
    assert s.fields["members"].child_relation.queryset == "default_members"
    track_filter.assert_called_once_with(event__organiser=orga)
    invite_filter.assert_called_once_with(team__organiser=orga)

def test_V2_134_BB_03_request_without_organiser_saved_instance(monkeypatch):
    track_filter, invite_filter = _stub_deps(monkeypatch)
    inst = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        events=SimpleNamespace(all=lambda: "qs_inst_events"),
        members=SimpleNamespace(all=lambda: "qs_inst_members"),
    )
    req = SimpleNamespace()
    s = TeamSerializer(instance=inst, context={"request": req})
    assert s.fields["limit_events"].child_relation.queryset == "qs_inst_events"
    assert s.fields["members"].child_relation.queryset == "qs_inst_members"
    assert s.fields["limit_tracks"].child_relation.queryset == "default_limit_tracks"
    assert s.fields["invites"].child_relation.queryset == "default_invites"
    track_filter.assert_not_called()
    invite_filter.assert_not_called()

def test_V2_134_BB_04_both_organiser_and_saved_instance(monkeypatch):
    _stub_deps(monkeypatch)
    orga = SimpleNamespace(events=SimpleNamespace(all=lambda: "qs_orga_events"))
    inst = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        events=SimpleNamespace(all=lambda: "qs_inst_events"),
        members=SimpleNamespace(all=lambda: "qs_inst_members"),
    )
    s = TeamSerializer(instance=inst, context={"request": SimpleNamespace(organiser=orga)})
    assert s.fields["limit_tracks"].child_relation.queryset == "qs_tracks"
    assert s.fields["invites"].child_relation.queryset == "qs_invites"
    assert s.fields["limit_events"].child_relation.queryset == "qs_inst_events"
    assert s.fields["members"].child_relation.queryset == "qs_inst_members"

def test_V2_134_BB_05_list_instance_skipped(monkeypatch):
    _stub_deps(monkeypatch)
    s = TeamSerializer(instance=[SimpleNamespace(), SimpleNamespace()])
    assert s.fields["limit_events"].child_relation.queryset == "default_limit_events"
    assert s.fields["members"].child_relation.queryset == "default_members"

def test_V2_134_BB_06_unsaved_instance_skipped(monkeypatch):
    _stub_deps(monkeypatch)
    inst = SimpleNamespace(_state=SimpleNamespace(adding=True))
    s = TeamSerializer(instance=inst)
    assert s.fields["limit_events"].child_relation.queryset == "default_limit_events"
    assert s.fields["members"].child_relation.queryset == "default_members"
```
