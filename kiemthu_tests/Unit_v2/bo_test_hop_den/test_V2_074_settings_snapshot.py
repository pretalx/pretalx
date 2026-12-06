"""V2-074 (settings_snapshot) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): forms / settings_keys, path ∈ data (cột JSON), path ∉ data (hierarkey settings)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.core.files import File
from django.core.files.base import ContentFile
from i18nfield.strings import LazyI18nString

from pretalx.common.log import settings_snapshot
from pretalx.event.models import Event


def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})


def _make_event(instance_data, *, locales=("en",), **settings_attrs):
    return SimpleNamespace(
        locales=list(locales),
        settings=SimpleNamespace(**settings_attrs),
        get_instance_data=lambda: dict(instance_data),
        _meta=Event._meta,
    )


def test_V2_074_BB_01():
    event = _make_event(
        {"display_settings": {"heading_font": "Foo", "text_font": ""}},
        mail_from="a@b.org",
    )
    form = _make_form({"heading_font": "display_settings"}, ("mail_from",))
    data = settings_snapshot(event, form)
    assert data["display_settings.heading_font"] == "Foo"
    assert "heading_font" not in data["display_settings"]
    assert "text_font" in data["display_settings"]
    assert data["settings.mail_from"] == "a@b.org"


def test_V2_074_BB_02():
    event = _make_event(
        {"display_settings": {}},
        locales=["en"],
        review_help_text=LazyI18nString({"en": "Hi", "de": "Hallo"}),
    )
    form = _make_form({"heading_font": "display_settings"}, ("review_help_text",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    # SAI_BANG: chỉ LazyGettextProxy mới bị lọc theo locale; dict lưu sẵn giữ nguyên
    assert data["settings.review_help_text"] == {"en": "Hi", "de": "Hallo"}


def test_V2_074_BB_03():
    event = _make_event(
        {"display_settings": None},
        some_file=File(ContentFile(b"x"), name="x/y.pdf"),
    )
    form = _make_form({"heading_font": "display_settings"}, ("some_file",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    assert data["display_settings"] == {}
    assert data["settings.some_file"] == "x/y.pdf"


def test_V2_074_BB_04():
    raw = {"name": {"en": "E"}, "display_settings": {"heading_font": "Foo"}}
    event = _make_event(raw)
    assert settings_snapshot(event) == raw
