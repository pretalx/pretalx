# U304 (redeem_access_code) — Bộ test Phân hoạch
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
@pytest.mark.parametrize('maximum_uses, redeemed', [(5, 3), (None, 7)], ids=['U304-BB-01', 'U304-BB-02'])
def test_redeem_access_code_success(maximum_uses, redeemed):
    code = SubmitterAccessCodeFactory(maximum_uses=maximum_uses, redeemed=redeemed)
    redeem_access_code(code)
    assert code.redeemed == redeemed + 1
    assert SubmitterAccessCode.objects.get(pk=code.pk).redeemed == redeemed + 1


@pytest.mark.django_db
@pytest.mark.parametrize('maximum_uses, redeemed', [(1, 3)], ids=['U304-BB-04'])
def test_redeem_access_code_exhausted(maximum_uses, redeemed):
    code = SubmitterAccessCodeFactory(maximum_uses=maximum_uses, redeemed=redeemed)
    with pytest.raises(SubmissionError, match=MSG):
        redeem_access_code(code)
    assert SubmitterAccessCode.objects.get(pk=code.pk).redeemed == redeemed


@pytest.mark.django_db
def test_U304_BB_03():
    code = SubmitterAccessCodeFactory(maximum_uses=5, redeemed=0)
    pk = code.pk
    SubmitterAccessCode.objects.filter(pk=pk).delete()
    code.pk = pk
    with pytest.raises(SubmissionError, match=MSG):
        redeem_access_code(code)
    assert not SubmitterAccessCode.objects.filter(pk=pk).exists()
