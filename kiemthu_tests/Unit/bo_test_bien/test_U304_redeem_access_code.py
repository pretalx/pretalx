# U304 (redeem_access_code) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.exceptions import SubmissionError


from pretalx.submission.domain.access_code import redeem_access_code


from pretalx.submission.models import SubmitterAccessCode


from tests.factories import SubmitterAccessCodeFactory


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


MSG = "This access code can no longer be used."


@pytest.mark.django_db
@pytest.mark.parametrize('maximum_uses, redeemed', [(0, 0), (5, 4)], ids=['U304-BB-06', 'U304-BB-07'])
def test_redeem_access_code_success(maximum_uses, redeemed):
    code = SubmitterAccessCodeFactory(maximum_uses=maximum_uses, redeemed=redeemed)
    redeem_access_code(code)
    assert code.redeemed == redeemed + 1
    assert SubmitterAccessCode.objects.get(pk=code.pk).redeemed == redeemed + 1


@pytest.mark.django_db
@pytest.mark.parametrize('maximum_uses, redeemed', [(5, 5), (5, 6)], ids=['U304-BB-05', 'U304-BB-08'])
def test_redeem_access_code_exhausted(maximum_uses, redeemed):
    code = SubmitterAccessCodeFactory(maximum_uses=maximum_uses, redeemed=redeemed)
    with pytest.raises(SubmissionError, match=MSG):
        redeem_access_code(code)
    assert SubmitterAccessCode.objects.get(pk=code.pk).redeemed == redeemed
