"""V2-119 (FontSelect.create_option) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value`, `self.fonts[value]` (khi `value` thuộc `self.fonts`), `self.default_font` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-119 (FontSelect.create_option) — Bộ test Phân hoạch
import pytest

from pretalx.common.forms.widgets import EnhancedSelect
from pretalx.orga.forms.widgets import FontSelect

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_super(monkeypatch):
    def fake_create_option(
        self, name, value, label, selected, index, subindex=None, attrs=None
    ):
        return {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": dict(attrs or {}),
        }

    monkeypatch.setattr(EnhancedSelect, "create_option", fake_create_option)


def test_V2_119_BB_01(stub_super):
    widget = FontSelect(fonts={"Inter": {"sample": "AaBb"}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert option["attrs"]["data-font-sample"] == "AaBb"


def test_V2_119_BB_02(stub_super):
    widget = FontSelect(fonts={"Roboto": {"sample": ""}})
    option = widget.create_option("font", "Roboto", "Roboto", False, 1)
    assert option["attrs"]["data-font-family"] == "Roboto"
    assert "data-font-sample" not in option["attrs"]


def test_V2_119_BB_03(stub_super):
    widget = FontSelect(fonts={"Inter": {}}, default_font="Titillium")
    option = widget.create_option("font", "Unknown", "Unknown", False, 2)
    assert "data-font-family" not in option["attrs"]
    assert "data-font-sample" not in option["attrs"]


def test_V2_119_BB_04(stub_super):
    widget = FontSelect(fonts={}, default_font="Titillium")
    option = widget.create_option("font", "", "Default", True, 0)
    assert option["attrs"]["data-font-family"] == "Titillium"
    assert "data-font-sample" not in option["attrs"]


def test_V2_119_BB_05(stub_super):
    widget = FontSelect(fonts={}, default_font=None)
    option = widget.create_option("font", "", "Default", False, 0)
    assert "data-font-family" not in option["attrs"]
    assert "data-font-sample" not in option["attrs"]
