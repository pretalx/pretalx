# U298 (set_verification_state) — Bộ test Phân hoạch
import pytest
from pretalx.person.domain.verification import set_verification_state
from pretalx.person.enums import EmailVerificationState
from tests.factories import UserFactory


ACTION = "pretalx.user.email.verification.set"


@pytest.mark.django_db
def test_U298_BB_01():
    user = UserFactory(email_verification_state=EmailVerificationState.UNVERIFIED)
    admin = UserFactory(is_administrator=True)
    set_verification_state(user, EmailVerificationState.VERIFIED, actor=admin)
    user.refresh_from_db()
    assert user.email_verification_state == EmailVerificationState.VERIFIED
    log = user.logged_actions().get(action_type=ACTION)
    assert log.is_orga_action is True
    assert log.person == admin
    assert log.data == {"state": EmailVerificationState.VERIFIED}


@pytest.mark.django_db
def test_U298_BB_02(mocker):
    user = UserFactory(email_verification_state=EmailVerificationState.UNVERIFIED)
    save = mocker.spy(user, "save")
    result = set_verification_state(
        user, EmailVerificationState.UNVERIFIED, actor=UserFactory()
    )
    assert result is None
    save.assert_not_called()
    assert not user.logged_actions().filter(action_type=ACTION).exists()


@pytest.mark.django_db
def test_U298_BB_03():
    with pytest.raises(ValueError, match="Administrators may only set accounts to verified or unverified"):
        set_verification_state(UserFactory(), "pending", actor=UserFactory())
