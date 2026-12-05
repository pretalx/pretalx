"""V2-171 (delivery_text) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `mail.event.mail_settings["signature"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-171 (delivery_text) — Bộ test Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.render import delivery_text

pytestmark = pytest.mark.unit


def _mail(text, signature):
    return SimpleNamespace(text=text, event=SimpleNamespace(mail_settings={"signature": signature}))


def test_V2_171_BB_06():
    assert delivery_text(_mail("Hi", "")) == "Hi"


def test_V2_171_BB_07():
    assert delivery_text(_mail("Hi", "a")) == "Hi\n-- \na"


def test_V2_171_BB_08():
    assert delivery_text(_mail("Hi", "--")) == "Hi\n-- \n--"


def test_V2_171_BB_09():
    assert delivery_text(_mail("Hi", "-- ")) == "Hi\n-- \n-- "


def test_V2_171_BB_10():
    assert delivery_text(_mail("Hi", "-- x")) == "Hi\n-- x"
