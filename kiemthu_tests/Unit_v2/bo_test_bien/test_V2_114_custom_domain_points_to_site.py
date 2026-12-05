"""V2-114 (custom_domain_points_to_site) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: so khớp (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U165 (custom_domain_points_to_site) — Bộ test Biên & Cận biên


import logging


import pytest


from django.core.exceptions import ValidationError


from pretalx.event.validators.event import (
    custom_domain_points_to_site,
    validate_attendee_signup_settings,
)


from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()


@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")


@pytest.fixture
def user(db):
    return UserFactory()


MOD = "pretalx.event.validators.event"


SITE = "pretalx.example.com"


def _resolver(mocker, mapping):
    def fake(host):
        result = mapping[host]
        if isinstance(result, Exception):
            raise result
        return result
    return mocker.patch(f"{MOD}._resolve_host", side_effect=fake)


@pytest.mark.parametrize('site_res, custom_res, expected', [(('a', {'1.2.3.4', '5.6.7.8'}), ('b', {'1.2.3.4'}), True), (('a', {'5.6.7.8'}), ('b', {'1.2.3.4'}), False)], ids=['U165-BB-09', 'U165-BB-10'])
def test_custom_domain_with_resolution(mocker, settings, site_res, custom_res, expected):
    settings.SITE_HOST = SITE
    _resolver(mocker, {SITE: site_res})
    assert custom_domain_points_to_site("https://conf.example.org", custom_res) is expected
