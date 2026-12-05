"""V2-171 (delivery_text) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): mail.event.mail_settings["signature"]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): mail.event, mail.event.mail_settings['signature']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.domain.render import delivery_text

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _mail_bva(text, signature):
    return SimpleNamespace(text=text, event=SimpleNamespace(mail_settings={"signature": signature}))

def test_V2_171_BB_06():
    assert delivery_text(_mail_bva("Hi", "")) == "Hi"

def test_V2_171_BB_07():
    assert delivery_text(_mail_bva("Hi", "a")) == "Hi\n-- \na"

def test_V2_171_BB_08():
    assert delivery_text(_mail_bva("Hi", "--")) == "Hi\n-- \n--"

def test_V2_171_BB_09():
    assert delivery_text(_mail_bva("Hi", "-- ")) == "Hi\n-- \n-- "

def test_V2_171_BB_10():
    assert delivery_text(_mail_bva("Hi", "-- x")) == "Hi\n-- x"
