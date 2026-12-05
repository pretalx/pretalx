"""V2-159 (TableSerializer.locale) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.options.get("locale")`, `self.all_locales` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.common.tables.export import ALL_LOCALES, TableSerializer


def _make_serializer(options, all_locales):
    event = SimpleNamespace(locales=["en", "de"], locale="en")
    return SimpleNamespace(event=event, options=options, all_locales=all_locales)


def test_v2_159_bb_01_valid_event_locale():
    s = _make_serializer({"locale": "de"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "de"


def test_v2_159_bb_02_none_locale_with_all_locales_true():
    s = _make_serializer({}, all_locales=True)
    assert TableSerializer.locale.func(s) is None


def test_v2_159_bb_03_all_locales_token_with_all_locales_true():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=True)
    assert TableSerializer.locale.func(s) is None


def test_v2_159_bb_04_none_locale_with_all_locales_false():
    s = _make_serializer({}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"


def test_v2_159_bb_05_all_locales_token_with_all_locales_false():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"


def test_v2_159_bb_06_unknown_locale_falls_back_to_event_locale():
    s = _make_serializer({"locale": "fr"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "en"
