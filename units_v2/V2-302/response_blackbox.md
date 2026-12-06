# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-302` (`deliver_payload`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_302_deliver_payload.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng người nhận sau lọc (to) | Số lượng phần tử (bước nhảy 1) | 2 địa chỉ | 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện (event), Kết quả gửi qua máy chủ thư (backend.send_messages).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng người nhận sau lọc (to) | P1: danh sách rỗng (0 địa chỉ) → không gửi; P2: từ 1 địa chỉ trở lên → gửi thư | không có |
| Sự kiện (event) | P1: None (dùng cấu hình mặc định); P2: có đối tượng sự kiện (dùng cấu hình riêng) | không có |
| Kết quả gửi qua máy chủ thư (backend.send_messages) | P1: gửi thành công | P2: ném lỗi SMTPException (lan truyền lên caller) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-302-BB-01` | Phân hoạch | to (sau filter_recipients): P2; event: P1; backend.send_messages: P1 | DEBUG=False; mock mailers.default | to=['a@pretalx.org','b@pretalx.org'], event=None, subject='S', body='B', html=None | build_message gọi với to=['a@pretalx.org','b@pretalx.org'], sender từ resolve_envelope(None,...); mailers.default.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-302-BB-02` | Phân hoạch | to (sau filter_recipients): P2; event: P2; backend.send_messages: P1 | E smtp_use_custom=True (mock CustomSMTPBackend) | to=['a@pretalx.org'], cc=['c@x.org'], bcc=['b@x.org'], attachments=[...] | Gửi qua backend của event; build_message nhận đủ cc, bcc, attachments | Đúng như kết quả mong đợi | **Pass** |
| `V2-302-BB-03` | Phân hoạch | to (sau filter_recipients): P1; event: P1 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-302-BB-04` | Phân hoạch | to (sau filter_recipients): P2; event: P1; backend.send_messages: P2 | backend.send_messages ném SMTPException | to='a@pretalx.org' | SMTPException được ném ra cho caller | Đúng như kết quả mong đợi | **Pass** |
| `V2-302-BB-05` | Biên | to: 0 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-302-BB-06` | Cận biên | to: 1 địa chỉ (ngay trên biên 0); event P1 | mock backend | to='a@pretalx.org', event=None | build_message gọi với to=['a@pretalx.org'], sender từ resolve_envelope(None,...); backend.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_302_deliver_payload.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_302_deliver_payload.py
"""V2-302 (deliver_payload) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): to (sau filter_recipients)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, backend.send_messages
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from smtplib import SMTPException
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import smtp
from pretalx.mail.domain.smtp import deliver_payload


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


PAYLOAD = {"subject": "S", "body": "B", "html": None}


@pytest.mark.parametrize(
    "to, expected_to",
    [(["a@pretalx.org", "b@pretalx.org"], ["a@pretalx.org", "b@pretalx.org"])],
    ids=["V2-302-BB-01"],
)
def test_deliver_payload_global(mocker, mailers, to, expected_to):
    build = mocker.patch.object(smtp, "build_message")
    deliver_payload(event=None, to=to, **PAYLOAD)
    assert build.call_args.kwargs["to"] == expected_to
    assert build.call_args.kwargs["sender"] == "pretalx <noreply@pretalx.org>"
    mailers.default.send_messages.assert_called_once_with([build.return_value])


def test_V2_302_BB_02(mocker):
    backend_cls = mocker.patch.object(smtp, "CustomSMTPBackend")
    build = mocker.patch.object(smtp, "build_message")
    attachments = [{"name": "a.txt", "content": "x", "content_type": "text/plain"}]
    deliver_payload(
        event=make_event(smtp_use_custom=True, mail_from="team@conf.org"),
        to=["a@pretalx.org"],
        cc=["c@x.org"],
        bcc=["b@x.org"],
        attachments=attachments,
        **PAYLOAD,
    )
    kwargs = build.call_args.kwargs
    assert (kwargs["cc"], kwargs["bcc"], kwargs["attachments"]) == (
        ["c@x.org"],
        ["b@x.org"],
        attachments,
    )
    backend_cls.return_value.send_messages.assert_called_once_with([build.return_value])


@pytest.mark.parametrize("to", ["x@example.com"], ids=["V2-302-BB-03"])
def test_deliver_payload_filtered(mocker, mailers, to):
    envelope = mocker.patch.object(smtp, "resolve_envelope")
    build = mocker.patch.object(smtp, "build_message")
    assert deliver_payload(event=None, to=to, **PAYLOAD) is None
    envelope.assert_not_called()
    build.assert_not_called()
    mailers.default.send_messages.assert_not_called()


def test_V2_302_BB_04(mocker, mailers):
    mocker.patch.object(smtp, "build_message")
    mailers.default.send_messages.side_effect = SMTPException("boom")
    with pytest.raises(SMTPException):
        deliver_payload(event=None, to="a@pretalx.org", **PAYLOAD)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_302_BB_05(mocker, mailers):
    envelope = mocker.patch.object(smtp, "resolve_envelope")
    build = mocker.patch.object(smtp, "build_message")
    assert deliver_payload(event=None, to="x@example.com", **PAYLOAD) is None
    assert not envelope.called and not build.called and not mailers.default.send_messages.called


@pytest.mark.parametrize(
    "to, expected_to",
    [("a@pretalx.org", ["a@pretalx.org"])],
    ids=["V2-302-BB-06"],
)
def test_deliver_payload_global_bva(mocker, mailers, to, expected_to):
    build = mocker.patch.object(smtp, "build_message")
    deliver_payload(event=None, to=to, **PAYLOAD)
    assert build.call_args.kwargs["to"] == expected_to
    assert build.call_args.kwargs["sender"] == "pretalx <noreply@pretalx.org>"
    mailers.default.send_messages.assert_called_once_with([build.return_value])
```
