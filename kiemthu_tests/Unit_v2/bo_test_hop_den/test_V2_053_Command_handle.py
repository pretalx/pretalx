"""V2-053 (Command.handle) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): options['interactive'], biến môi trường (non-interactive), create_organiser_with_team
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from io import StringIO

import pytest

from django.core.management import call_command

from django.test import override_settings

from pretalx.common.management.commands.init import Command

from pretalx.event.models import Organiser

from tests.factories import OrganiserFactory, UserFactory

@pytest.mark.django_db
def test_U104_BB_01(monkeypatch):
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("DJANGO_SUPERUSER_PASSWORD", "secret12345")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "My Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "myorg")
    out = StringIO()
    with override_settings(SITE_URL="https://pretalx.example.org"):
        call_command("init", "--no-input", stdout=out)
    output = out.getvalue()
    org = Organiser.objects.get(slug="myorg")
    assert org.teams.filter(members__email="admin@example.org").exists()
    assert "Create your first event at https://pretalx.example.org/orga/event/new/" in output
    assert "https://pretalx.example.org/orga/organiser/myorg/teams/" in output

@pytest.mark.django_db
def test_U104_BB_02(mocker):
    UserFactory(is_administrator=True)
    mocker.patch("pretalx.common.management.commands.init.call_command")
    mocker.patch.object(Command, "get_nonempty", side_effect=["Org", "org"])
    out = StringIO()
    call_command("init", stdout=out)
    output = out.getvalue()
    assert "You can abort this command at any time using C-c, and it will save no data." in output
    assert Organiser.objects.filter(slug="org").exists()
    assert "Now that this is done, you can:" in output

@pytest.mark.django_db
@pytest.mark.parametrize(
    "missing_var, empty_val",
    [
        ("DJANGO_SUPERUSER_EMAIL", None),
        ("PRETALX_INIT_ORGANISER_NAME", None),
        ("PRETALX_INIT_ORGANISER_SLUG", None),
        ("PRETALX_INIT_ORGANISER_SLUG", ""),
    ],
    ids=["U104-BB-03", "U104-BB-04", "U104-BB-05", "U104-BB-06"],
)
def test_init_missing_env_vars(monkeypatch, missing_var, empty_val):
    env = {
        "DJANGO_SUPERUSER_EMAIL": "admin@example.org",
        "DJANGO_SUPERUSER_PASSWORD": "secret",
        "PRETALX_INIT_ORGANISER_NAME": "Org",
        "PRETALX_INIT_ORGANISER_SLUG": "org",
    }
    for k, v in env.items():
        if k == missing_var:
            if empty_val is None:
                monkeypatch.delenv(k, raising=False)
            else:
                monkeypatch.setenv(k, empty_val)
        else:
            monkeypatch.setenv(k, v)
    out = StringIO()
    with pytest.raises(SystemExit) as exc:
        call_command("init", "--no-input", stdout=out)
    assert exc.value.code == -1
    assert missing_var in out.getvalue()

@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD",
    strict=True,
)
def test_U104_BB_07(monkeypatch, mocker):
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "org")
    monkeypatch.delenv("DJANGO_SUPERUSER_PASSWORD", raising=False)
    mock_cs = mocker.patch("pretalx.common.management.commands.init.call_command")
    out = StringIO()
    with pytest.raises(SystemExit) as exc:
        call_command("init", "--no-input", stdout=out)
    assert exc.value.code == -1
    assert "DJANGO_SUPERUSER_PASSWORD" in out.getvalue()
    mock_cs.assert_not_called()

@pytest.mark.django_db
def test_U104_BB_08(monkeypatch):
    OrganiserFactory(slug="dup")
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("DJANGO_SUPERUSER_PASSWORD", "secret12345")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "dup")
    out = StringIO()
    with pytest.raises(SystemExit) as exc:
        call_command("init", "--no-input", stdout=out)
    assert exc.value.code == -1
    assert "\n  " in out.getvalue()

@pytest.mark.django_db
def test_U104_BB_09(mocker):
    OrganiserFactory(slug="dup")
    UserFactory(is_administrator=True)
    mocker.patch("pretalx.common.management.commands.init.call_command")
    mocker.patch.object(Command, "get_nonempty", side_effect=["Org", "dup", "org2"])
    out = StringIO()
    call_command("init", stdout=out)
    assert Organiser.objects.filter(slug="org2").exists()
    assert "\n  " in out.getvalue()
