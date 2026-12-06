"""V2-114 (custom_domain_points_to_site) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số lượng IP trùng khớp (custom_ips)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value, settings.SITE_HOST, custom_resolution, _resolve_host(SITE_HOST), canonical
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import logging
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.event import (
    custom_domain_points_to_site,
    validate_attendee_signup_settings,
)
from tests.factories import EventFactory, OrganiserFactory, UserFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def test_U165_BB_01(mocker, settings):
    settings.SITE_HOST = SITE
    mock = _resolver(mocker, {"conf.example.org": (SITE, {"1.1.1.1"}), SITE: (SITE, {"9.9.9.9"})})
    assert custom_domain_points_to_site("https://conf.example.org:8443") is True
    mock.assert_any_call("conf.example.org")

@pytest.mark.parametrize('site_res, custom_res, expected', [(('a', {'1.2.3.4', '5.6.7.8'}), ('b', {'1.2.3.4'}), True), (('a', {'5.6.7.8'}), ('b', {'9.9.9.9'}), False)], ids=['U165-BB-02', 'U165-BB-03'])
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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('site_res, custom_res, expected', [(('a', {'1.2.3.4', '5.6.7.8'}), ('b', {'1.2.3.4'}), True), (('a', {'5.6.7.8'}), ('b', {'1.2.3.4'}), False), (('a', {'1.2.3.4', '5.6.7.8', '9.9.9.9'}), ('b', {'1.2.3.4', '5.6.7.8'}), True)], ids=['U165-BB-09', 'U165-BB-10', 'U165-BB-11'])
def test_custom_domain_with_resolution_bva(mocker, settings, site_res, custom_res, expected):
    settings.SITE_HOST = SITE
    _resolver(mocker, {SITE: site_res})
    assert custom_domain_points_to_site("https://conf.example.org", custom_res) is expected
