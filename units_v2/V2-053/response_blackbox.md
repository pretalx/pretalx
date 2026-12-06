# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-053` (`Command.handle`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_053_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Options['interactive'] | P1: True → hỏi qua prompt; P2: False → đọc biến môi trường | — |
| Biến môi trường (non-interactive) | P1: DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG đều khác rỗng | P2: thiếu một biến; P3: biến = '' ; P4: thiếu DJANGO_SUPERUSER_PASSWORD |
| Create_organiser_with_team | P1: thành công | P2: ValidationError (slug trùng/không hợp lệ) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-053-BB-01` | Phân hoạch | options['interactive']: P2; biến môi trường (non-interactive): P1; create_organiser_with_team: P1 | env đủ DJANGO_SUPERUSER_EMAIL, PRETALX_INIT_ORGANISER_NAME, PRETALX_INIT_ORGANISER_SLUG + DJANGO_SUPERUSER_PASSWORD; SITE_URL='https://pretalx.example.org' | call_command('init', '--no-input') | createsuperuser gọi với interactive=False; tạo Organiser slug theo env + team chứa user admin mới; stdout có 'Create your first event at https://pretalx.example.org/orga/event/new/' và URL team | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-02` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P1 | mock get_nonempty trả name 'Org', slug 'org'; mock createsuperuser; chưa có organiser 'org' | call_command('init') | stdout có 'You can abort this command at any time using C-c, and it will save no data.'; tạo organiser 'org' + team; in 'Now that this is done, you can:'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-03` | Phân hoạch | biến môi trường (non-interactive): P2 (email) | thiếu DJANGO_SUPERUSER_EMAIL (các biến khác đủ) | call_command('init', '--no-input') | stdout lỗi 'You must provide the environment variable DJANGO_SUPERUSER_EMAIL if you run this command in non-interactive mode.'; SystemExit(-1); không tạo user | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-04` | Phân hoạch | biến môi trường (non-interactive): P2 (name) | thiếu PRETALX_INIT_ORGANISER_NAME | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_NAME; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-05` | Phân hoạch | biến môi trường (non-interactive): P2 (slug) | thiếu PRETALX_INIT_ORGANISER_SLUG | call_command('init', '--no-input') | Thông báo nhắc PRETALX_INIT_ORGANISER_SLUG; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-06` | Phân hoạch | biến môi trường (non-interactive): P3 | PRETALX_INIT_ORGANISER_SLUG='' (các biến khác đủ) | call_command('init', '--no-input') | Coi như thiếu: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-07` | Phân hoạch | biến môi trường (non-interactive): P4 | đủ 3 biến nhưng thiếu DJANGO_SUPERUSER_PASSWORD | call_command('init', '--no-input') | Mong đợi báo thiếu DJANGO_SUPERUSER_PASSWORD và thoát -1 trước khi gọi createsuperuser; thực tế không kiểm tra [NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, có thể thiếu biến password] | Fail (NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD) | **Fail** |
| `V2-053-BB-08` | Phân hoạch | create_organiser_with_team: P2 (non-interactive) | env đủ, slug đã tồn tại | call_command('init', '--no-input') | stdout in từng message ValidationError dạng '  <message>'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-053-BB-09` | Phân hoạch | options['interactive']: P1; create_organiser_with_team: P2 (interactive) | mock get_nonempty trả name 'Org', slug lần 1 'dup' (trùng), lần 2 'org2'; mock createsuperuser | call_command('init') | in lỗi slug lần 1; lặp hỏi slug; tạo organiser 'org2'; không SystemExit | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_053_Command_handle.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_053_Command_handle.py
"""V2-053 (Command.handle) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): options['interactive'], biến môi trường (non-interactive), create_organiser_with_team
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from io import StringIO
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.db.transaction import Atomic

from pretalx.common.management.commands import init as init_mod


def _make_command(monkeypatch):
    monkeypatch.setattr(Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *args: None)
    cmd = init_mod.Command(stdout=StringIO(), no_color=True)
    return cmd


def _stub_admin_user(monkeypatch, user=None):
    admin_user = user or SimpleNamespace(id=1, email="admin@example.org", is_administrator=True)
    monkeypatch.setattr(
        init_mod.User.objects,
        "order_by",
        lambda *args: SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(first=lambda: admin_user)
        ),
    )
    return admin_user


def test_V2_053_BB_01(monkeypatch, mocker):
    cmd = _make_command(monkeypatch)
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("DJANGO_SUPERUSER_PASSWORD", "secret12345")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "My Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "myorg")
    monkeypatch.setattr(init_mod.settings, "SITE_URL", "https://pretalx.example.org")

    mock_cs = mocker.patch.object(init_mod, "call_command")
    admin_user = _stub_admin_user(monkeypatch)
    created = []

    def fake_create_organiser(*, name, slug, users):
        created.append((name, slug, users))
        return SimpleNamespace(slug=slug), SimpleNamespace(pk=7)

    monkeypatch.setattr(init_mod, "create_organiser_with_team", fake_create_organiser)

    cmd.handle(interactive=False)

    output = cmd.stdout.getvalue()
    mock_cs.assert_called_once_with("createsuperuser", interactive=False)
    assert created == [("My Org", "myorg", [admin_user])]
    assert "Create your first event at https://pretalx.example.org/orga/event/new/" in output
    assert "https://pretalx.example.org/orga/organiser/myorg/teams/" in output


def test_V2_053_BB_02(monkeypatch, mocker):
    cmd = _make_command(monkeypatch)
    mock_cs = mocker.patch.object(init_mod, "call_command")
    admin_user = _stub_admin_user(monkeypatch)
    mocker.patch.object(cmd, "get_nonempty", side_effect=["Org", "org"])
    created = []

    def fake_create_organiser(*, name, slug, users):
        created.append((name, slug, users))
        return SimpleNamespace(slug=slug), SimpleNamespace(pk=1)

    monkeypatch.setattr(init_mod, "create_organiser_with_team", fake_create_organiser)

    cmd.handle(interactive=True)

    output = cmd.stdout.getvalue()
    mock_cs.assert_called_once_with("createsuperuser", interactive=True)
    assert "You can abort this command at any time using C-c, and it will save no data." in output
    assert created == [("Org", "org", [admin_user])]
    assert "Now that this is done, you can:" in output


@pytest.mark.parametrize(
    "missing_var, empty_val",
    [
        ("DJANGO_SUPERUSER_EMAIL", None),
        ("PRETALX_INIT_ORGANISER_NAME", None),
        ("PRETALX_INIT_ORGANISER_SLUG", None),
        ("PRETALX_INIT_ORGANISER_SLUG", ""),
    ],
    ids=["V2-053-BB-03", "V2-053-BB-04", "V2-053-BB-05", "V2-053-BB-06"],
)
def test_init_missing_env_vars(monkeypatch, missing_var, empty_val):
    cmd = _make_command(monkeypatch)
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
    with pytest.raises(SystemExit) as exc:
        cmd.handle(interactive=False)
    assert exc.value.code == -1
    assert missing_var in cmd.stdout.getvalue()


# NGHI LỖI: required_env_vars lặp 'DJANGO_SUPERUSER_EMAIL' hai lần, thiếu DJANGO_SUPERUSER_PASSWORD
def test_V2_053_BB_07(monkeypatch, mocker):
    cmd = _make_command(monkeypatch)
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "org")
    monkeypatch.delenv("DJANGO_SUPERUSER_PASSWORD", raising=False)
    mock_cs = mocker.patch.object(init_mod, "call_command")
    _stub_admin_user(monkeypatch)
    monkeypatch.setattr(
        init_mod,
        "create_organiser_with_team",
        lambda *, name, slug, users: (SimpleNamespace(slug=slug), SimpleNamespace(pk=1)),
    )
    with pytest.raises(SystemExit) as exc:
        cmd.handle(interactive=False)
    assert exc.value.code == -1
    assert "DJANGO_SUPERUSER_PASSWORD" in cmd.stdout.getvalue()
    mock_cs.assert_not_called()


def test_V2_053_BB_08(monkeypatch, mocker):
    cmd = _make_command(monkeypatch)
    monkeypatch.setenv("DJANGO_SUPERUSER_EMAIL", "admin@example.org")
    monkeypatch.setenv("DJANGO_SUPERUSER_PASSWORD", "secret12345")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_NAME", "Org")
    monkeypatch.setenv("PRETALX_INIT_ORGANISER_SLUG", "dup")
    mocker.patch.object(init_mod, "call_command")
    _stub_admin_user(monkeypatch)
    monkeypatch.setattr(
        init_mod,
        "create_organiser_with_team",
        lambda **kwargs: (_ for _ in ()).throw(
            ValidationError(["Organiser with this Slug already exists."])
        ),
    )
    with pytest.raises(SystemExit) as exc:
        cmd.handle(interactive=False)
    assert exc.value.code == -1
    assert "\n  " in cmd.stdout.getvalue()


def test_V2_053_BB_09(monkeypatch, mocker):
    cmd = _make_command(monkeypatch)
    mocker.patch.object(init_mod, "call_command")
    admin_user = _stub_admin_user(monkeypatch)
    mocker.patch.object(cmd, "get_nonempty", side_effect=["Org", "dup", "org2"])
    created = []

    def fake_create_organiser(*, name, slug, users):
        if slug == "dup":
            raise ValidationError(["Organiser with this Slug already exists."])
        created.append((name, slug, users))
        return SimpleNamespace(slug=slug), SimpleNamespace(pk=2)

    monkeypatch.setattr(init_mod, "create_organiser_with_team", fake_create_organiser)
    cmd.handle(interactive=True)
    assert created == [("Org", "org2", [admin_user])]
    assert "\n  " in cmd.stdout.getvalue()
```
