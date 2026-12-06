# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-080` (`EventForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_080_EventForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phông chữ trả về từ `get_fonts(instance)` | Số lượng phần tử (bước nhảy 1) | 3 phông | 0 (không có phông; không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền quản trị (`is_administrator`), Cờ tính năng `show_featured`, Tên miền riêng của sự kiện (`instance.custom_domain`), Trạng thái hiển thị ngôn ngữ hệ thống (`visible`), Ngôn ngữ trong danh sách plugin bật (`plugin_locales`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền quản trị (`is_administrator`) | P1: `True`; P2: `False` hoặc không truyền (mặc định `False`) | — |
| Cờ tính năng `show_featured` | P1: `'never'` (xóa trường `featured_sessions_text`); P2: giá trị khác `'never'` | — |
| Tên miền riêng của sự kiện (`instance.custom_domain`) | P1: rỗng; P2: có tên miền | — |
| Trạng thái hiển thị ngôn ngữ hệ thống (`visible`) | P1: hiển thị (`True`); P2: ẩn (`False`) | — |
| Ngôn ngữ trong danh sách plugin bật (`plugin_locales`) | P1: có trong `plugin_locales`; P2: không có trong `plugin_locales` | — |
| Số phông chữ trả về từ `get_fonts(instance)` | P1: rỗng (xóa `heading_font` và `text_font`); P2: có ít nhất 1 phông | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-080-BB-01` | Phân hoạch | is_administrator: P1; show_featured: P1; custom_domain: P1; visible: P1; get_fonts: P1 | event không custom_domain; feature_flags['show_featured']='never'; LANGUAGES chứa 'en' (visible); get_fonts trả {} | EventForm(instance=event, is_administrator=True) | fields['slug'].disabled == False, help_text slug giữ mặc định; 'featured_sessions_text' không có trong fields; slug widget không có addon_before custom domain; choices locales chứa 'en'; 'heading_font' và 'text_font' bị xóa; initial['locales']==event.locales | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-02` | Phân hoạch | is_administrator: P2; show_featured: P2; custom_domain: P2; visible: P2; plugin_locales: P1; get_fonts: P2 | event.custom_domain='https://conf.example.org'; show_featured='always'; LANGUAGES_INFORMATION['xx']['visible']=False, 'xx' trong event.plugin_locales; get_fonts trả {'Roboto':...} | EventForm(instance=event) | fields['slug'].disabled == True, help_text slug = 'Please contact your administrator if you need to change the short name of your event.'; 'featured_sessions_text' có trong fields, help_text show_featured chứa 'href="<event.urls.featured>"'; slug addon_before == 'https://conf.example.org/'; choices locales chứa 'xx'; heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')], widget FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-03` | Phân hoạch | is_administrator: P1; show_featured: P2; custom_domain: P1; visible: P2; plugin_locales: P2; get_fonts: P1 | LANGUAGES_INFORMATION['yy']['visible']=False, 'yy' không trong plugin_locales; get_fonts trả {} | EventForm(instance=event, is_administrator=True) | choices của locales không chứa 'yy'; 'featured_sessions_text' có trong fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-04` | Biên | số phông chữ = 0 | get_fonts trả {} | EventForm(instance=event) | 'heading_font' và 'text_font' bị xóa khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-05` | Cận biên | số phông chữ = 1 | get_fonts trả {'Roboto':...} | EventForm(instance=event) | heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')]; text_font.choices == [('', 'Muli (Default)'), ('Roboto','Roboto')]; widget là FontSelect | Đúng như kết quả mong đợi | **Pass** |
| `V2-080-BB-06` | Cận biên | số phông chữ = 2 | get_fonts trả {'Zilla':..., 'Arial':...} | EventForm(instance=event) | choices sau phần tử mặc định được sắp xếp: [('Arial','Arial'),('Zilla','Zilla')] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_080_EventForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_080_EventForm___init.py
"""V2-080 (EventForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số phông chữ trả về từ get_fonts(instance)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_administrator, feature_flag show_featured, instance.custom_domain, trạng thái visible của ngôn ngữ, plugin_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.conf import settings

from pretalx.event.interfaces.forms import event as mod
from pretalx.event.interfaces.forms.event import EventForm
from pretalx.event.models import Event
from pretalx.orga.forms.widgets import FontSelect

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


class _DummyRelQuery:
    def __init__(self, pks=()):
        self._pks = list(pks)

    def all(self):
        return self

    def filter(self, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._pks)


@pytest.fixture
def event(monkeypatch):
    monkeypatch.setattr(Event, "submission_types", property(lambda self: self._sub_types_qs))
    monkeypatch.setattr(Event, "tracks", property(lambda self: self._tracks_qs))
    monkeypatch.setattr(
        Event,
        "plugin_locales",
        property(lambda self: getattr(self, "_plugin_locales", [])),
    )
    ev = Event(
        slug="conf",
        name="Conf",
        locales="en",
        content_locales="en",
        custom_domain="",
        feature_flags={"show_featured": "always", "use_tracks": True},
    )
    ev.urls = SimpleNamespace(featured="/conf/featured/")
    ev._plugin_locales = []
    ev.available_content_locales = [("en", "English")]
    ev._sub_types_qs = _DummyRelQuery()
    ev._tracks_qs = _DummyRelQuery()
    return ev


FONT = {"src": "x"}


@pytest.fixture
def fonts(mocker):
    return lambda value: mocker.patch.object(mod, "get_fonts", return_value=value)


@pytest.fixture
def hidden_locale(mocker):
    def _setup(code, in_plugins):
        mocker.patch.object(settings, "LANGUAGES", [*settings.LANGUAGES, (code, code)])
        info = {
            **settings.LANGUAGES_INFORMATION,
            code: {"code": code, "name": code, "natural_name": code, "visible": False},
        }
        mocker.patch.object(settings, "LANGUAGES_INFORMATION", info)
        mocker.patch.object(
            Event,
            "plugin_locales",
            new_callable=mocker.PropertyMock,
            return_value=[code] if in_plugins else [],
        )

    return _setup


def _locale_codes(form):
    return [c[0] for c in form.fields["locales"].choices]


def test_V2_080_BB_01(event, fonts):
    fonts({})
    event.feature_flags["show_featured"] = "never"
    form = EventForm(instance=event, is_administrator=True)
    slug = form.fields["slug"]
    assert slug.disabled is False
    assert "administrator" not in str(slug.help_text)
    assert "featured_sessions_text" not in form.fields
    assert slug.widget.addon_before == f"{settings.SITE_URL}/"
    assert "en" in _locale_codes(form)
    assert "heading_font" not in form.fields and "text_font" not in form.fields
    assert form.initial["locales"] == event.locales


def test_V2_080_BB_02(event, fonts, hidden_locale):
    fonts({"Roboto": FONT})
    hidden_locale("xx", in_plugins=True)
    event.custom_domain = "https://conf.example.org"
    event.feature_flags["show_featured"] = "always"
    form = EventForm(instance=event)
    slug = form.fields["slug"]
    assert slug.disabled is True
    assert str(slug.help_text) == (
        "Please contact your administrator if you need to change the short name of your event."
    )
    assert "featured_sessions_text" in form.fields
    assert f'href="{event.urls.featured}"' in form.fields["show_featured"].help_text
    assert slug.widget.addon_before == "https://conf.example.org/"
    assert "xx" in _locale_codes(form)
    heading = form.fields["heading_font"]
    assert heading.choices == [("", "Titillium Web (Default)"), ("Roboto", "Roboto")]
    assert isinstance(heading.widget, FontSelect)


def test_V2_080_BB_03(event, fonts, hidden_locale):
    fonts({})
    hidden_locale("yy", in_plugins=False)
    event.feature_flags["show_featured"] = "always"
    form = EventForm(instance=event, is_administrator=True)
    assert "yy" not in _locale_codes(form)
    assert "featured_sessions_text" in form.fields


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_080_BB_04(event, fonts):
    fonts({})
    form = EventForm(instance=event)
    assert "heading_font" not in form.fields and "text_font" not in form.fields


def test_V2_080_BB_05(event, fonts):
    fonts({"Roboto": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices == [("", "Titillium Web (Default)"), ("Roboto", "Roboto")]
    assert form.fields["text_font"].choices == [("", "Muli (Default)"), ("Roboto", "Roboto")]
    assert isinstance(form.fields["heading_font"].widget, FontSelect)
    assert isinstance(form.fields["text_font"].widget, FontSelect)


def test_V2_080_BB_06(event, fonts):
    fonts({"Zilla": FONT, "Arial": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices[1:] == [("Arial", "Arial"), ("Zilla", "Zilla")]
```
