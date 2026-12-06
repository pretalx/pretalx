# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-081` (`resolve_envelope`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số địa chỉ phản hồi truyền vào (`reply_to`) | Số lượng phần tử (bước nhảy 1) | 3 địa chỉ | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng sự kiện (`event`), Cờ dùng SMTP riêng (`smtp_use_custom`), Địa chỉ gửi tùy chỉnh (`mail_settings['mail_from']`), Địa chỉ phản hồi cấu hình sự kiện (`mail_settings['reply_to']`), Email của sự kiện (`event.email`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách địa chỉ phản hồi truyền vào (`reply_to`) | P1: rỗng (`None` hoặc chuỗi rỗng hoặc `[]`); P2: chuỗi phân tách dấu phẩy; P3: danh sách chuỗi | — |
| Đối tượng sự kiện (`event`) | P1: `None` (thư hệ thống); P2: đối tượng `Event` | — |
| Cờ dùng SMTP riêng (`smtp_use_custom`) | P1: `False` → dùng `MAIL_FROM`; P2: `True` | — |
| Địa chỉ gửi tùy chỉnh (`mail_settings['mail_from']`) | P1: rỗng; P2: có giá trị | — |
| Địa chỉ phản hồi cấu hình sự kiện (`mail_settings['reply_to']`) | P1: rỗng; P2: có giá trị | — |
| Email của sự kiện (`event.email`) | P1: có giá trị; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-081-BB-01` | Phân hoạch | reply_to: P2; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, 'a@x.org,b@y.org') | ('pretalx <noreply@pretalx.org>', ['a@x.org','b@y.org'], mailers.default) | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-02` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P1; mail_from: P1; settings reply_to: P1; event.email: P1 | E.name='Conf', E.email='orga@conf.org', smtp_use_custom=False, reply_to='' | resolve_envelope(E, None) | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <orga@conf.org>']; backend mailers.default | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-03` | Phân hoạch | reply_to: P3; event: P2; smtp_use_custom: P2; mail_from: P2; settings reply_to: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='Team <team@conf.org>', mail_settings reply_to='help@conf.org' | resolve_envelope(E, ['x@y.org']) | sender=='Conf <team@conf.org>'; reply_to==['x@y.org'] (ưu tiên tham số, không định dạng lại); backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-04` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P2; mail_from: P1; settings reply_to: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='', mail_settings reply_to='help@conf.org'; settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(E, '') | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <help@conf.org>']; backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-05` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P1; mail_from: P1; settings reply_to: P1; event.email: P2 | smtp_use_custom=False, mail_settings reply_to='', E.email='' | resolve_envelope(E, None) | Mong đợi reply_to==[]; thực tế ['Conf <>'] [NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>'] | Fail (NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>') | **Fail** |
| `V2-081-BB-06` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P2; mail_from: P2; settings reply_to: P1 | smtp_use_custom=True, mail_from='team@conf.org', mail_settings reply_to='' | resolve_envelope(E, None) | Mong đợi reply_to==[] (không có Reply-To); thực tế reply_to=='' được bọc thành ['Conf <>'] [NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']] | Fail (NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']) | **Fail** |
| `V2-081-BB-07` | Biên | số địa chỉ reply_to = 0; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, None) | reply_to == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-08` | Cận biên | số địa chỉ reply_to = 2 (chuỗi có phần rỗng); event: P2 | E.name='Conf', E.email='orga@conf.org' | resolve_envelope(E, 'a@x.org,,b@y.org') | reply_to==['a@x.org','b@y.org'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-09` | Cận biên | số địa chỉ reply_to = 1; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, ['a@x.org']) | reply_to == ['a@x.org'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py
"""V2-081 (resolve_envelope) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reply_to (tham số)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, smtp_use_custom, mail_settings['mail_from'], mail_settings['reply_to'], event.email
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.mail.domain import smtp
from pretalx.mail.domain.smtp import resolve_envelope
from pretalx.mail.smtp import CustomSMTPBackend

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

SMTP_BACKEND = "django.core.mail.backends.smtp.EmailBackend"


@pytest.fixture(autouse=True)
def _mail_settings(settings):
    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": SMTP_BACKEND}}
    settings.MAIL_FROM = "noreply@pretalx.org"


def make_event(**mail_settings):
    base = {
        "smtp_use_custom": False,
        "smtp_host": "smtp.x.org",
        "smtp_port": 587,
        "smtp_username": "u",
        "smtp_password": "p",
        "smtp_use_tls": True,
        "smtp_use_ssl": False,
        "mail_from": "",
        "reply_to": "",
    }
    base.update(mail_settings)
    return SimpleNamespace(name="Conf", email="orga@conf.org", mail_settings=base)


@pytest.fixture
def mailers(mocker):
    return mocker.patch.object(smtp, "mailers")


def test_V2_081_BB_01(mailers):
    assert resolve_envelope(None, "a@x.org,b@y.org") == (
        "pretalx <noreply@pretalx.org>",
        ["a@x.org", "b@y.org"],
        mailers.default,
    )


def test_V2_081_BB_02(mailers):
    sender, reply_to, backend = resolve_envelope(make_event(), None)
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <orga@conf.org>"]
    assert backend is mailers.default


def test_V2_081_BB_03():
    event = make_event(
        smtp_use_custom=True, mail_from="Team <team@conf.org>", reply_to="help@conf.org"
    )
    sender, reply_to, backend = resolve_envelope(event, ["x@y.org"])
    assert sender == "Conf <team@conf.org>"
    assert reply_to == ["x@y.org"]
    assert isinstance(backend, CustomSMTPBackend)


def test_V2_081_BB_04():
    event = make_event(smtp_use_custom=True, mail_from="", reply_to="help@conf.org")
    sender, reply_to, backend = resolve_envelope(event, "")
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <help@conf.org>"]
    assert isinstance(backend, CustomSMTPBackend)


# NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>'
def test_V2_081_BB_05(mailers):
    event = make_event()
    event.email = ""
    assert resolve_envelope(event, None)[1] == []


# NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']
def test_V2_081_BB_06():
    event = make_event(smtp_use_custom=True, mail_from="team@conf.org", reply_to="")
    assert resolve_envelope(event, None)[1] == []


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_081_BB_07(mailers):
    assert resolve_envelope(None, None)[1] == []


def test_V2_081_BB_08(mailers):
    assert resolve_envelope(make_event(), "a@x.org,,b@y.org")[1] == ["a@x.org", "b@y.org"]


def test_V2_081_BB_09(mailers):
    assert resolve_envelope(None, ["a@x.org"])[1] == ["a@x.org"]
```
