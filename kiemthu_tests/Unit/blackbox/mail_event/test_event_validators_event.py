import logging

import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.event import (
    custom_domain_points_to_site,
    validate_attendee_signup_settings,
)

MOD = "pretalx.event.validators.event"
SITE = "pretalx.example.com"


@pytest.mark.parametrize(
    "value",
    [{}, {"signup_domains": ["example.org", "conf.example.com"]}, None,
     {"signup_domains": []}, {"signup_domains": ["example.org"]}],
    ids=["U188-BB-01", "U188-BB-02", "U188-BB-03", "U188-BB-07", "U188-BB-08"],
)
def test_validate_attendee_signup_settings_ok(value):
    assert validate_attendee_signup_settings(value) is None


@pytest.mark.parametrize(
    "value, message, code",
    [
        (["a.com"], "Attendee signup settings must be a dictionary.", "not_dict"),
        ({"signup_domains": "example.org"}, "signup_domains must be a list of domain strings.",
         "domains_not_list"),
        ({"signup_domains": ["not a domain"]}, "Enter a valid domain name.", None),
        ({"signup_domains": ["example.org", "not a domain"]}, "Enter a valid domain name.", None),
    ],
    ids=["U188-BB-04", "U188-BB-05", "U188-BB-06", "U188-BB-09"],
)
def test_validate_attendee_signup_settings_raises(value, message, code):
    with pytest.raises(ValidationError) as exc:
        validate_attendee_signup_settings(value)
    assert exc.value.messages == [message]
    if code:
        assert exc.value.code == code


def _resolver(mocker, mapping):
    def fake(host):
        result = mapping[host]
        if isinstance(result, Exception):
            raise result
        return result
    return mocker.patch(f"{MOD}._resolve_host", side_effect=fake)


def test_U165_BB_01(mocker, settings):
    settings.SITE_HOST = SITE
    mock = _resolver(mocker, {"conf.example.org": (SITE, {"1.1.1.1"}), SITE: (SITE, {"9.9.9.9"})})
    assert custom_domain_points_to_site("https://conf.example.org:8443") is True
    mock.assert_any_call("conf.example.org")


@pytest.mark.parametrize(
    "site_res, custom_res, expected",
    [
        (("a", {"1.2.3.4", "5.6.7.8"}), ("b", {"1.2.3.4"}), True),
        (("a", {"5.6.7.8"}), ("b", {"9.9.9.9"}), False),
        (("a", {"1.2.3.4", "5.6.7.8"}), ("b", {"1.2.3.4"}), True),
        (("a", {"5.6.7.8"}), ("b", {"1.2.3.4"}), False),
    ],
    ids=["U165-BB-02", "U165-BB-03", "U165-BB-09", "U165-BB-10"],
)
def test_custom_domain_with_resolution(mocker, settings, site_res, custom_res, expected):
    settings.SITE_HOST = SITE
    _resolver(mocker, {SITE: site_res})
    assert custom_domain_points_to_site("https://conf.example.org", custom_res) is expected


@pytest.mark.parametrize(
    "site_host, value",
    [(SITE, ""), ("", "https://conf.example.org")],
    ids=["U165-BB-04", "U165-BB-05"],
)
def test_custom_domain_no_resolve(mocker, settings, site_host, value):
    settings.SITE_HOST = site_host
    mock = mocker.patch(f"{MOD}._resolve_host")
    assert custom_domain_points_to_site(value) is True
    mock.assert_not_called()


@pytest.mark.xfail(
    reason="NGHI LỖI: value[len('https://'):] giả định scheme https, với 'http://' host bị sai",
    strict=True,
)
def test_U165_BB_06(mocker, settings):
    settings.SITE_HOST = SITE
    mock = mocker.patch(f"{MOD}._resolve_host", return_value=("x", {"1.1.1.1"}))
    custom_domain_points_to_site("http://conf.example.org")
    assert mock.call_args_list[0].args[0] == "conf.example.org"


def test_U165_BB_07(mocker, settings):
    settings.SITE_HOST = SITE
    mock = _resolver(mocker, {"conf.example.org": OSError("nx")})
    assert custom_domain_points_to_site("https://conf.example.org") is True
    mock.assert_called_once_with("conf.example.org")


def test_U165_BB_08(mocker, settings, caplog):
    settings.SITE_HOST = SITE
    _resolver(mocker, {SITE: OSError("nx")})
    with caplog.at_level(logging.WARNING, logger=MOD):
        result = custom_domain_points_to_site(
            "https://conf.example.org", ("conf.example.org", {"1.2.3.4"})
        )
    assert result is True
    assert "Cannot resolve own site host" in caplog.text
