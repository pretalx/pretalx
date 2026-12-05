# U298 (set_verification_state) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.person.domain import verification
from pretalx.person.enums import EmailVerificationState


pytestmark = pytest.mark.unit

def _make_user(state):
    calls = {"saved": [], "logged": []}
    user = SimpleNamespace(
        email_verification_state=state,
        save=lambda **kwargs: calls["saved"].append(kwargs),
        log_action=lambda action, **kwargs: calls["logged"].append((action, kwargs)),
    )
    return user, calls


def test_set_verification_state_rejects_invalid_state():
    user, calls = _make_user(EmailVerificationState.UNVERIFIED)

    with pytest.raises(ValueError, match="verified or unverified"):
        verification.set_verification_state(user, "pending", actor="admin")

    assert calls["saved"] == []
    assert calls["logged"] == []


def test_set_verification_state_returns_early_when_unchanged():
    user, calls = _make_user(EmailVerificationState.VERIFIED)

    result = verification.set_verification_state(
        user, EmailVerificationState.VERIFIED, actor="admin"
    )

    assert result is None
    assert calls["saved"] == []
    assert calls["logged"] == []


@pytest.mark.parametrize(
    ("initial_state", "target_state"),
    (
        (EmailVerificationState.UNVERIFIED, EmailVerificationState.VERIFIED),
        (EmailVerificationState.VERIFIED, EmailVerificationState.UNVERIFIED),
    ),
)
def test_set_verification_state_updates_and_logs(initial_state, target_state):
    user, calls = _make_user(initial_state)
    actor = SimpleNamespace(pk=42)

    verification.set_verification_state(user, target_state, actor=actor)

    assert user.email_verification_state == target_state
    assert calls["saved"] == [{"update_fields": ["email_verification_state"]}]
    assert calls["logged"] == [
        (
            "pretalx.user.email.verification.set",
            {"person": actor, "orga": True, "data": {"state": target_state}},
        )
    ]
