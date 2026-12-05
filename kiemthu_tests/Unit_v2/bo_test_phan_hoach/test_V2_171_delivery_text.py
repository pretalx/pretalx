"""V2-171 (delivery_text) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `mail.event.mail_settings["signature"]`, `mail.event` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-171 (delivery_text) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.render import delivery_text

pytestmark = pytest.mark.unit


def _mail(text, signature=None, with_event=True):
    event = SimpleNamespace(mail_settings={"signature": signature}) if with_event else None
    return SimpleNamespace(text=text, event=event)


def test_V2_171_BB_01():
    assert delivery_text(_mail("Hello", with_event=False)) == "Hello"


def test_V2_171_BB_02():
    assert delivery_text(_mail("Hello", signature="")) == "Hello"


def test_V2_171_BB_03():
    assert delivery_text(_mail("Hello", signature="-- \nTeam")) == "Hello\n-- \nTeam"


def test_V2_171_BB_04():
    assert delivery_text(_mail("Hello", signature="  -- \nTeam")) == "Hello\n  -- \nTeam"


def test_V2_171_BB_05():
    assert delivery_text(_mail("Hello", signature="Best regards")) == "Hello\n-- \nBest regards"
