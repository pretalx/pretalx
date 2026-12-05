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
