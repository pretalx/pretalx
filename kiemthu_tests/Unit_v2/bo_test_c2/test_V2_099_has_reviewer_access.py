# V2-099 (has_reviewer_access) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ObjectDoesNotExist

from pretalx.submission.rules import has_reviewer_access

pytestmark = pytest.mark.unit


def _user(*, anon=False, perms=("is_reviewer",), tracks=None):
    return SimpleNamespace(
        is_anonymous=anon,
        get_permissions_for_event=MagicMock(return_value=set(perms)),
        get_reviewer_tracks=MagicMock(return_value=tracks),
    )


def _sub(*, visibility="all", track_id=1, assigned=()):
    phase = None if visibility is None else SimpleNamespace(proposal_visibility=visibility)
    return SimpleNamespace(
        event=SimpleNamespace(active_review_phase=phase),
        track_id=track_id,
        assigned_reviewers=SimpleNamespace(all=lambda: list(assigned)),
    )


def test_c2_L157_true_none_and_anonymous():
    """Phủ nhánh L157->L158 (Đúng)."""
    sub = _sub()
    assert has_reviewer_access(None, sub) is False
    assert has_reviewer_access(_user(anon=True), sub) is False


def test_c2_L162_except_attribute_error_and_object_does_not_exist():
    """Phủ nhánh except (AttributeError, ObjectDoesNotExist) tại L162->L163."""
    user = _user()

    class RaiseAttr:
        def __getattr__(self, name):
            if name == "event":
                raise AttributeError("broken event")
            raise AttributeError(name)

    class RaiseDNE:
        @property
        def event(self):
            raise ObjectDoesNotExist()

    assert has_reviewer_access(user, RaiseAttr()) is False
    assert has_reviewer_access(user, RaiseDNE()) is False


def test_c2_L164_true_no_event_no_phase_no_perm():
    """Phủ nhánh L157->L159 (Sai) và L164->L169 (Đúng)."""
    assert has_reviewer_access(_user(), SimpleNamespace(event=None)) is False
    assert has_reviewer_access(_user(), _sub(visibility=None)) is False
    assert has_reviewer_access(_user(perms=()), _sub(visibility="all")) is False


def test_c2_L170_true_L172_true_all_tracks_none():
    """Phủ nhánh L164->L170 (Sai), L170->L171 (Đúng), L172->L173 (Đúng)."""
    assert has_reviewer_access(_user(tracks=None), _sub(visibility="all")) is True


def test_c2_L170_true_L172_false_track_filter():
    """Phủ nhánh L170->L171 (Đúng), L172->L174 (Sai) cả khớp và không khớp."""
    assert has_reviewer_access(_user(tracks=[1]), _sub(visibility="all", track_id=1)) is True
    assert has_reviewer_access(_user(tracks=[2]), _sub(visibility="all", track_id=1)) is False


def test_c2_L170_false_assigned_reviewers():
    """Phủ nhánh L170->L175 (Sai) cả True và False."""
    u = _user()
    assert has_reviewer_access(u, _sub(visibility="assigned", assigned=[u])) is True
    assert has_reviewer_access(u, _sub(visibility="assigned", assigned=[])) is False
