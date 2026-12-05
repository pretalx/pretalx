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
